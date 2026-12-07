"""
Assignment 3: evaluation (`main.py evaluate`).

Over eval/questions.csv it reports, in this order:

1. Retrieval: hit rate at 1, 3 and 5, for vector and for hybrid retrieval.
2. The agent's answer to every question, saved in eval/answers.jsonl, with
   what code can check: whether it refused when it should, whether its
   citations are valid, and whether it cites the expected article.
3. An LLM judge that grades each answer with the rubric in eval/rubric.md and
   the retrieved passages as evidence, saved in eval/verdicts.jsonl. It is
   skipped while the rubric is still the template.
4. Agreement between the judge and eval/human_labels.csv.

The printed report is also saved in eval/summary.md. Answers and verdicts
are cached, so a second run costs nothing for what did not change.

How eval/questions.csv is read:

- kind: `single`, `multi` or `unanswerable`.
- expected_source: the file name of the document, as in the chunk metadata
  (`ley-168-21.pdf`). Several are separated by `;`. Empty if unanswerable.
- expected_location: the article, as `Artículo 80` (or just `80`), or the
  ordinal in a document headed by ordinals (`PRIMERO`). Several are separated
  by `;` and paired with the sources in order; a single source serves every
  location. Empty if unanswerable.

Each answerable question costs one embedding the first time it is seen; the
vector is then saved in index/query_embeddings.jsonl.
"""

import csv
import hashlib
import json
import re
import statistics
import time
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import agent
import embeddings
import index
import retrieval

ROOT = Path(__file__).resolve().parent
QUESTIONS_FILE = ROOT / "eval" / "questions.csv"
ANSWERS_FILE = ROOT / "eval" / "answers.jsonl"  # the agent's record for every question
RUBRIC_FILE = ROOT / "eval" / "rubric.md"
VERDICTS_FILE = ROOT / "eval" / "verdicts.jsonl"  # the judge's grades
JUDGE_CACHE_FILE = ROOT / "eval" / "judge_cache.jsonl"
HUMAN_LABELS_FILE = ROOT / "eval" / "human_labels.csv"
SUMMARY_FILE = ROOT / "eval" / "summary.md"
# The same model as the agent, only because it was the one free model answering reliably when this was built
# (see agent.MODEL). A judge that is a different model is better practice: change this when one is reachable.
# Verdicts are cached by model, so changing it asks for every verdict again.
JUDGE_MODEL = "gemini-3.5-flash-lite"
RUBRIC_NOT_WRITTEN = "TODO"  # while the rubric holds this word, it is still the template
# The pace of the agent and the judge, which share one model: after a request that reached it, the run waits long
# enough to stay under this. Set low because the free tier's per-minute limits are not published.
MODEL_CALLS_PER_MINUTE = 10
LEVELS = ("correct", "partly correct", "wrong")  # the three levels of correctness, named as in eval/rubric.md
# What the judge and eval/human_labels.csv both grade, and the values each grade takes: supported is 1 for yes, 0 for no.
GRADES = {"correct": LEVELS, "supported": (1, 0)}
KINDS = ("single", "multi", "unanswerable")
MODES = ("vector", "hybrid")
KS = (1, 3, 5)
ARTICLE = re.compile(r"(?:art(?:[íi]culo|\.)?\s*)?(\d+)", re.IGNORECASE)

Passage = tuple[str, int]  # (source file, article number)


@dataclass(frozen=True)
class Question:
    id: str
    text: str
    kind: str
    expected: tuple[Passage, ...]  # empty for an unanswerable question
    reference: str = ""  # the reference answer


def parse_location(location: str) -> int:
    """The article number written in an expected_location: "Artículo 80", "80" or an ordinal."""
    match = ARTICLE.fullmatch(location)
    if match:
        return int(match.group(1))
    if location.upper() in index.ORDINALS:
        return index.ORDINALS[location.upper()]
    raise ValueError(f"expected_location {location!r} is not an article such as 'Artículo 80' or an ordinal such as 'PRIMERO'")


def parse_expected(sources: str, locations: str, known_sources: set[str]) -> tuple[Passage, ...]:
    """The passages a question expects, from its expected_source and expected_location cells."""
    source_list = [source.strip() for source in sources.split(";") if source.strip()]
    location_list = [location.strip() for location in locations.split(";") if location.strip()]
    if not source_list or not location_list:
        raise ValueError("an answerable question needs both an expected_source and an expected_location")
    if len(source_list) == 1:
        source_list = source_list * len(location_list)
    if len(source_list) != len(location_list):
        raise ValueError(
            f"{len(source_list)} sources for {len(location_list)} locations; write one source for all, or one each"
        )
    for source in source_list:
        if source not in known_sources:
            raise ValueError(f"expected_source {source!r} is not a document of the index ({', '.join(sorted(known_sources))})")
    return tuple((source, parse_location(location)) for source, location in zip(source_list, location_list))


def read_questions(path: Path, known_sources: set[str]) -> list[Question]:
    """The questions of the test set. A row that breaks the format is an error naming its id."""
    questions = []
    with path.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            text = (row.get("question") or "").strip()
            if not text:
                continue
            identifier, kind = row["id"].strip(), row["kind"].strip().lower()
            sources, locations = row["expected_source"].strip(), row["expected_location"].strip()
            try:
                if kind not in KINDS:
                    raise ValueError(f"kind {kind!r} is not one of {', '.join(KINDS)}")
                if kind == "unanswerable":
                    if sources or locations:
                        raise ValueError("an unanswerable question must leave expected_source and expected_location empty")
                    expected: tuple[Passage, ...] = ()
                else:
                    expected = parse_expected(sources, locations, known_sources)
            except ValueError as error:
                raise ValueError(f"{path.name}, question {identifier}: {error}.") from error
            questions.append(Question(identifier, text, kind, expected, (row.get("reference_answer") or "").strip()))
    return questions


def score_retrieval(questions: list[Question], retrieve: Callable[[str, str], list[dict]]) -> dict:
    """Count hits at each k for each mode. `retrieve(question, mode)` returns the top chunks, best first.

    A passage is found at k when one of the top k chunks comes from its document
    and article. A question is a hit when at least one of its passages is found.
    Unanswerable questions are skipped.
    """
    answerable = [question for question in questions if question.kind != "unanswerable"]
    groups = {name: Counter() for name in ["all", *dict.fromkeys(question.kind for question in answerable)]}
    several: Counter = Counter()  # questions that expect two or more passages
    for question in answerable:
        for name in ("all", question.kind):
            groups[name]["n"] += 1
        if len(question.expected) > 1:
            several["n"] += 1
        for mode in MODES:
            results = retrieve(question.text, mode)
            for k in KS:
                top = {(result["source"], result["article"]) for result in results[:k]}
                found = [passage in top for passage in question.expected]
                for name in ("all", question.kind):
                    groups[name][mode, k] += any(found)
                if len(question.expected) > 1:
                    several[mode, k, "any"] += any(found)
                    several[mode, k, "all"] += all(found)
    return {"skipped": len(questions) - len(answerable), "groups": groups, "several": several}


def share(hits: int, total: int) -> str:
    return f"{hits}/{total} ({hits / total:.0%})"


def render(scores: dict) -> list[str]:
    """The hit rates as text tables."""
    total = scores["groups"]["all"]["n"]
    lines = [
        f"Retrieval hit rate over {total} answerable questions ({scores['skipped']} unanswerable skipped).",
        "A question is a hit at k when a chunk of an expected document and article is among the top k.",
        "",
        f"{'questions':<12}{'n':>4}  " + "  ".join(f"{f'{mode} @{k}':>14}" for mode in MODES for k in KS),
    ]
    for name, counts in scores["groups"].items():
        lines.append(
            f"{name:<12}{counts['n']:>4}  "
            + "  ".join(f"{share(counts[mode, k], counts['n']):>14}" for mode in MODES for k in KS)
        )
    several = scores["several"]
    lines += ["", f"Questions that expect two or more passages: {several['n']}."]
    if several["n"]:
        lines.append(f"{'mode':<8}{'k':>3}  {'at least one found':>20}  {'all found':>14}")
        for mode in MODES:
            for k in KS:
                lines.append(
                    f"{mode:<8}{k:>3}  {share(several[mode, k, 'any'], several['n']):>20}  "
                    f"{share(several[mode, k, 'all'], several['n']):>14}"
                )
    return lines


# ---------------------------------------------------------------------------
# The agent's answers, and what code can check about them
# ---------------------------------------------------------------------------


def is_quota_error(error: Exception) -> bool:
    """A quota limit, or the model being unavailable or silent for now: reasons to stop and try again later, not bugs."""
    return isinstance(error, TimeoutError) or any(
        sign in str(error) for sign in ("RESOURCE_EXHAUSTED", "429", "UNAVAILABLE", "503")
    )


def run_agent(
    questions: list[Question], ask: Callable[[str], dict], answers_path: Path, sleep: Callable[[float], None] = time.sleep
) -> list[dict]:
    """Ask the agent every question, saving the answers so far after each one.

    A quota error, or the model being unavailable, stops the run without an
    error: what was answered is saved and cached, and the next run only asks
    the rest. Any other error is raised.

    After an answer that reached the model, the run waits until its model
    calls fit the pace of MODEL_CALLS_PER_MINUTE. A cached answer costs no
    request, so nothing follows it.
    """
    rows: list[dict] = []
    for position, question in enumerate(questions, 1):
        try:
            record = ask(question.text)
        except Exception as error:
            if not is_quota_error(error):
                raise
            print(
                f"STOPPED BEFORE THE END: the model refused or was unavailable at question {question.id}.\n{error}\n"
                f"{len(rows)} of {len(questions)} questions are answered and saved. Run the evaluation again to ask the rest."
            )
            break
        rows.append({"id": question.id, "kind": question.kind, **record})
        answers_path.parent.mkdir(parents=True, exist_ok=True)
        answers_path.write_text(
            "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8"
        )
        print(
            f"  {position}/{len(questions)} {question.id}: {'refused' if record['refused'] else 'answered'}, "
            f"{record['model_calls']} model calls, {record['searches']} searches"
            + (" (cached)" if record.get("cached") else ""),
            flush=True,
        )
        if not record.get("cached"):
            pause = 60 * record["model_calls"] / MODEL_CALLS_PER_MINUTE - record["latency_seconds"]
            if pause > 0:
                sleep(pause)
    return rows


def check_answer(question: Question, record: dict) -> dict:
    """What code can tell about one answer.

    - refusal_ok: an unanswerable question was refused, any other was not.
    - citations_valid: nothing was blocked, every citation was among the
      retrieved chunks, and an answer that is not a refusal cites something.
    - expected_cited / all_expected_cited: one / every expected article is
      among the citations. None for an unanswerable question.

    The citations are read from the answer's text, as the parser reads it now,
    and not from the list saved with the answer: an answer saved before a
    change of the parser is then checked like a new one.
    """
    expected = [index.citation_tag(source, number) for source, number in question.expected]
    cited = retrieval.cited_tags(record["answer"])
    found = [tag in cited for tag in expected]
    return {
        "refusal_ok": record["refused"] == (question.kind == "unanswerable"),
        "citations_valid": (
            not record["blocked"]
            and all(tag in record["retrieved"] for tag in cited)
            and (record["refused"] or bool(cited))
        ),
        "expected_cited": any(found) if expected else None,
        "all_expected_cited": all(found) if expected else None,
    }


def render_answers(questions: list[Question], rows: list[dict]) -> list[str]:
    """The code checks and the cost of the agent's answers, as text."""
    by_id = {question.id: question for question in questions}
    checks = {row["id"]: check_answer(by_id[row["id"]], row) for row in rows}
    lines = [f"Agent answers: {len(rows)} of {len(questions)} questions, saved in {ANSWERS_FILE.relative_to(ROOT)}.", ""]
    for name, groups in (
        ("refused when it should, and only then", ("unanswerable", "single", "multi")),
        ("citations valid", ("unanswerable", "single", "multi")),
        ("cites an expected article", ("single", "multi")),
        ("cites every expected article", ("multi",)),
    ):
        key = {
            "refused when it should, and only then": "refusal_ok",
            "citations valid": "citations_valid",
            "cites an expected article": "expected_cited",
            "cites every expected article": "all_expected_cited",
        }[name]
        chosen = [row for row in rows if row["kind"] in groups]
        if not chosen:
            continue
        parts = [f"all {share(sum(bool(checks[row['id']][key]) for row in chosen), len(chosen))}"]
        for kind in groups:
            of_kind = [row for row in chosen if row["kind"] == kind]
            if of_kind and len(groups) > 1:
                parts.append(f"{kind} {share(sum(bool(checks[row['id']][key]) for row in of_kind), len(of_kind))}")
        lines.append(f"{name + ':':<40}" + ", ".join(parts))
    failed = [
        f"{row['id']} ({', '.join(name for name, passed in checks[row['id']].items() if passed is False)})"
        for row in rows
        if any(passed is False for passed in checks[row["id"]].values())
    ]
    blocked = [row["id"] for row in rows if row["blocked"]]
    fresh = [row for row in rows if not row.get("cached")]
    tokens = [row["input_tokens"] + row["output_tokens"] for row in rows]
    seconds = [row["latency_seconds"] for row in rows]
    lines += [
        f"Questions failing a check: {', '.join(failed) or 'none'}",
        f"Answers blocked by the citation guardrail: {', '.join(blocked) or 'none'}",
        "",
        f"Cost of the {len(rows)} answers: {sum(row['model_calls'] for row in rows)} model calls, "
        f"{sum(row['input_tokens'] for row in rows):,} input and {sum(row['output_tokens'] for row in rows):,} output "
        f"tokens, {sum(row['searches'] for row in rows)} searches, "
        f"{sum(row['embeddings_sent'] for row in rows)} search embeddings sent.",
        *(
            [
                f"Tokens per question: mean {statistics.mean(tokens):,.0f}, median {statistics.median(tokens):,.0f}, "
                f"max {max(tokens):,}.",
                f"Latency per question: mean {statistics.mean(seconds):.1f} s, median {statistics.median(seconds):.1f} s, "
                f"max {max(seconds):.1f} s.",
            ]
            if rows
            else ["No answers."]
        ),
        f"Spent in this run: {sum(row['model_calls'] for row in fresh)} model calls for {len(fresh)} questions; "
        f"the other {len(rows) - len(fresh)} came from the cache.",
    ]
    return lines


# ---------------------------------------------------------------------------
# The LLM judge
# ---------------------------------------------------------------------------


def rubric_is_written(rubric: str) -> bool:
    """False for an empty rubric and for the template, which still says TODO."""
    return bool(rubric.strip()) and RUBRIC_NOT_WRITTEN not in rubric


def judge_prompt(rubric: str, question: Question, row: dict) -> str:
    """Everything the judge reads for one answer."""
    passages = "\n\n".join(step["result"] for step in row["trace"] if step["tool"] == "search" and step["ran"])
    levels = " or ".join([", ".join(f'"{level}"' for level in LEVELS[:-1]), f'"{LEVELS[-1]}"'])
    return "\n".join([
        "You are grading one answer of an assistant that answers questions about the customs legislation of the",
        "Dominican Republic using only passages it retrieved. Grade it with the rubric. Judge from the rubric, the",
        "reference answer and the retrieved passages alone, not from what you know about the law.",
        "",
        "# Rubric",
        rubric.strip(),
        "",
        f"# Kind of question\n{question.kind}",
        "",
        f"# Question\n{question.text}",
        "",
        f"# Reference answer\n{question.reference}",
        "",
        f"# The assistant's answer\n{row['answer']}",
        "",
        f"# Passages the assistant retrieved\n{passages or '(it retrieved nothing)'}",
        "",
        "# What to return",
        f'A JSON object with exactly these fields: "correct" ({levels}), "supported" (1 or 0)',
        'and "reason" (one or two sentences explaining both grades).',
    ])


# The reply the judge model must give. The Gemini API holds the model to this schema.
JUDGE_REPLY_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "correct": {"type": "STRING", "enum": list(LEVELS)},
        "supported": {"type": "INTEGER"},
        "reason": {"type": "STRING"},
    },
    "required": ["correct", "supported", "reason"],
}


def judge(question: Question, row: dict, rubric: str, generate: Callable[[str], str]) -> dict:
    """One answer graded by the judge. `generate` sends a prompt to the judge model and returns its text."""
    reply = generate(judge_prompt(rubric, question, row))
    try:
        data = json.loads(reply)
        grades = {name: data[name] for name in GRADES}
        for name, grade in grades.items():
            if isinstance(grade, bool) or grade not in GRADES[name]:
                raise ValueError(f"{name} is not one of {', '.join(map(str, GRADES[name]))}")
    except (ValueError, KeyError, TypeError) as error:
        raise ValueError(
            f"The judge's reply for question {row['id']} is not a level of correctness and a supported grade of 1 or 0 "
            f"({error!r}): {reply[:300]!r}"
        ) from error
    return {"id": row["id"], **grades, "reason": str(data.get("reason", ""))}


def gemini_judge(model: str = JUDGE_MODEL) -> Callable[[str], str]:
    """The real judge: one request per answer, temperature 0, a JSON reply."""
    from google import genai
    from google.genai import types

    from api_key import load_api_key

    # The retries are for the model's passing troubles: a per-minute limit, or "503 high demand".
    retries = types.HttpRetryOptions(attempts=3, http_status_codes=[429, 503])
    options = types.HttpOptions(retry_options=retries, timeout=agent.REQUEST_TIMEOUT * 1000)  # milliseconds
    client = genai.Client(api_key=load_api_key(), http_options=options)
    config = types.GenerateContentConfig(
        temperature=0,
        response_mime_type="application/json",
        response_schema=JUDGE_REPLY_SCHEMA,
    )

    def generate(prompt: str) -> str:
        return client.models.generate_content(model=model, contents=prompt, config=config).text

    return generate


def judge_all(
    questions: list[Question],
    rows: list[dict],
    rubric: str,
    generate: Callable[[str], str],
    cache_path: Path,
    model: str,
    sleep: Callable[[float], None] = time.sleep,
) -> list[dict]:
    """A verdict for every answer. One already given for the same model, rubric, answer and passages is reused.

    After a verdict asked of the model, the run waits to keep the pace of MODEL_CALLS_PER_MINUTE.
    """
    by_id = {question.id: question for question in questions}
    cache = agent.load_cache(cache_path)
    verdicts = []
    for row in rows:
        question = by_id[row["id"]]
        key = hashlib.sha256(f"{model}\n{judge_prompt(rubric, question, row)}".encode()).hexdigest()
        if key not in cache:
            cache[key] = judge(question, row, rubric, generate)
            agent.save_to_cache(cache_path, key, cache[key])
            sleep(60 / MODEL_CALLS_PER_MINUTE)
        verdicts.append(cache[key])
    return verdicts


def render_verdicts(rows: list[dict], verdicts: list[dict]) -> list[str]:
    """The judge's grades as text: the answers at each level of correctness, in all and by kind, and the supported rate.

    The supported rate is given apart for refusals and for real answers: the
    fixed refusal makes no claims, so it always counts as supported.
    """

    def levels(group: list[dict]) -> str:
        return ", ".join(
            f"{share(sum(verdict['correct'] == level for verdict in group), len(group))} {level}" for level in LEVELS
        )

    refused = {row["id"]: row["refused"] for row in rows}
    kind = {row["id"]: row["kind"] for row in rows}
    lines = [f"  correct, all: {levels(verdicts)}"]
    for name in KINDS:
        of_kind = [verdict for verdict in verdicts if kind[verdict["id"]] == name]
        if of_kind:
            lines.append(f"  correct, {name}: {levels(of_kind)}")
    for name, group in (
        ("real answers", [verdict for verdict in verdicts if not refused[verdict["id"]]]),
        ("refusals", [verdict for verdict in verdicts if refused[verdict["id"]]]),
    ):
        rate = share(sum(verdict["supported"] for verdict in group), len(group)) if group else "none"
        lines.append(f"  supported, {name}: {rate}")
    return lines


# ---------------------------------------------------------------------------
# Agreement with the human labels
# ---------------------------------------------------------------------------


def read_human_labels(path: Path) -> dict[str, dict]:
    """The grades in eval/human_labels.csv: question id -> {"correct": one of LEVELS, "supported": 0 or 1}."""
    labels = {}
    with path.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            identifier = (row.get("id") or "").strip()
            if not identifier:
                continue
            correct, supported = (row.get("correct") or "").strip().lower(), (row.get("supported") or "").strip()
            if correct not in LEVELS or supported not in ("0", "1"):
                raise ValueError(
                    f"{path.name}, question {identifier}: correct must be one of {', '.join(LEVELS)} and supported "
                    f"0 or 1, not {{'correct': {correct!r}, 'supported': {supported!r}}}."
                )
            labels[identifier] = {"correct": correct, "supported": int(supported)}
    return labels


def agreement(human: dict[str, dict], verdicts: list[dict]) -> dict:
    """For each grade, how often the judge and the human agree on the questions both graded, and Cohen's kappa.

    Correctness has three levels and supported two; the kappa is the plain
    (unweighted) one over the values the grade takes. It is agreement beyond
    what chance would give, and None when chance alone already explains all
    of it (both always gave the same grade). `confusions` counts each pair of
    different grades as (human, judge).
    """
    result = {}
    for name, values in GRADES.items():
        pairs = [(verdict["id"], human[verdict["id"]][name], verdict[name]) for verdict in verdicts if verdict["id"] in human]
        count = len(pairs)
        agree = sum(mine == theirs for _, mine, theirs in pairs)
        entry = {
            "n": count,
            "agree": agree,
            "kappa": None,
            "confusions": dict(Counter((mine, theirs) for _, mine, theirs in pairs if mine != theirs)),
            "disagreements": sorted(identifier for identifier, mine, theirs in pairs if mine != theirs),
        }
        if count:
            chance = sum(
                sum(mine == value for _, mine, _ in pairs) * sum(theirs == value for _, _, theirs in pairs) / count**2
                for value in values
            )
            if chance < 1:
                entry["kappa"] = round((agree / count - chance) / (1 - chance), 3)
        result[name] = entry
    return result


def render_agreement(result: dict) -> list[str]:
    lines = ["Agreement between the judge and eval/human_labels.csv, on the questions both graded:"]
    for name, entry in result.items():
        if not entry["n"]:
            lines.append(f"  {name}: no question graded by both.")
            continue
        kappa = "not defined (no variation)" if entry["kappa"] is None else f"{entry['kappa']:.3f}"
        differences = "; ".join(
            f"human {mine} and judge {theirs}: {entry['confusions'].get((mine, theirs), 0)}"
            for mine in GRADES[name]
            for theirs in GRADES[name]
            if mine != theirs
        )
        lines.append(
            f"  {name}: {share(entry['agree'], entry['n'])} agree, Cohen's kappa {kappa}. "
            f"{differences[0].upper()}{differences[1:]}. "
            f"Disagreements: {', '.join(entry['disagreements']) or 'none'}."
        )
    return lines


# ---------------------------------------------------------------------------
# The stage
# ---------------------------------------------------------------------------


def main() -> None:
    retriever = retrieval.Retriever(index.open_snapshot())
    known_sources = {record["source"] for record in retriever.records.values()} | set(index.DOCUMENTS)
    questions = read_questions(QUESTIONS_FILE, known_sources)
    if not questions:
        print(f"{QUESTIONS_FILE.relative_to(ROOT)} has no questions yet, so there is nothing to evaluate.")
        return
    report: list[str] = []

    def say(*lines: str) -> None:
        report.extend(lines)
        print("\n".join(lines), flush=True)

    def finish() -> None:
        SUMMARY_FILE.write_text("# Evaluation summary\n\n```text\n" + "\n".join(report) + "\n```\n", encoding="utf-8")
        print(f"\nWrote {SUMMARY_FILE.relative_to(ROOT)}")

    # 1. Retrieval
    answerable = [question for question in questions if question.kind != "unanswerable"]
    if answerable:
        prompts = [embeddings.query_prompt(question.text) for question in answerable]
        run = embeddings.embed_missing(prompts, index.QUERY_EMBEDDINGS_FILE, embeddings.gemini_embedder())
        say(
            f"Question embeddings: {run.sent} sent to the API in this run, "
            f"{run.saved - run.sent} already saved, {run.remaining} remaining."
        )
        if run.remaining:
            say(f"STOPPED BEFORE THE END: {run.stopped}", "Run `uv run python main.py evaluate` again to send the rest.")
            finish()
            return
        vectors = embeddings.load_cache(index.QUERY_EMBEDDINGS_FILE)

        def retrieve(question: str, mode: str) -> list[dict]:
            vector = vectors[embeddings.cache_key(embeddings.query_prompt(question))]
            return retriever.search(question, vector, retrieval.Setting(mode, max(KS)))

        say("", *render(score_retrieval(questions, retrieve)))

    # 2. The agent on every question, and the checks code can do
    say("", f"Asking the agent ({agent.MODEL}, retrieval {retrieval.current_setting().mode}:{retrieval.current_setting().k}) ...")
    rows = run_agent(questions, lambda text: agent.ask(text, approve=agent.deny_all), ANSWERS_FILE)
    if rows:
        say("", *render_answers(questions, rows))
    if len(rows) < len(questions):
        say("", f"The agent answered {len(rows)} of {len(questions)} questions, so the judge was not run.")
        finish()
        return

    # 3. The judge, and 4. its agreement with the human labels
    rubric = RUBRIC_FILE.read_text(encoding="utf-8") if RUBRIC_FILE.is_file() else ""
    if not rubric_is_written(rubric):
        say("", f"LLM judge: skipped. {RUBRIC_FILE.relative_to(ROOT)} is still the template; write the rubric to run it.")
        finish()
        return
    try:
        verdicts = judge_all(questions, rows, rubric, gemini_judge(), JUDGE_CACHE_FILE, JUDGE_MODEL)
    except Exception as error:
        if not is_quota_error(error):
            raise
        say(
            "",
            f"LLM judge ({JUDGE_MODEL}): STOPPED BEFORE THE END, the model refused or was unavailable.",
            str(error),
            "The verdicts already given are cached. Run the evaluation again to ask for the rest.",
        )
        finish()
        return
    VERDICTS_FILE.write_text("".join(json.dumps(verdict, ensure_ascii=False) + "\n" for verdict in verdicts), encoding="utf-8")
    say(
        "",
        f"LLM judge ({JUDGE_MODEL}), saved in {VERDICTS_FILE.relative_to(ROOT)}:",
        *render_verdicts(rows, verdicts),
    )
    labels = read_human_labels(HUMAN_LABELS_FILE) if HUMAN_LABELS_FILE.is_file() else {}
    if labels:
        say("", *render_agreement(agreement(labels, verdicts)))
    else:
        say("", f"Agreement: {HUMAN_LABELS_FILE.relative_to(ROOT)} has no grades yet.")
    finish()


if __name__ == "__main__":
    main()
