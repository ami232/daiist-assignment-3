"""The evaluation. Retrieval, the agent and the judge are faked here: no test calls the Gemini API."""

import json

import pytest

from agent import REFUSAL
from evaluate import (
    JUDGE_REPLY_SCHEMA,
    MODEL_CALLS_PER_MINUTE,
    Question,
    agreement,
    check_answer,
    judge,
    judge_all,
    parse_expected,
    read_human_labels,
    read_questions,
    render_agreement,
    render_answers,
    render_verdicts,
    rubric_is_written,
    run_agent,
    score_retrieval,
)

HEADER = "id,question,kind,expected_source,expected_location,reference_answer\n"
KNOWN = {"ley-168-21.pdf", "decreto-755-22.pdf", "norma-01-2023.pdf"}


def test_one_source_and_one_location_is_one_expected_passage():
    assert parse_expected("ley-168-21.pdf", "Artículo 80", KNOWN) == (("ley-168-21.pdf", 80),)
    assert parse_expected("ley-168-21.pdf", "80", KNOWN) == (("ley-168-21.pdf", 80),)


def test_several_sources_and_locations_are_paired_in_order():
    assert parse_expected("ley-168-21.pdf; decreto-755-22.pdf", "Artículo 80; Artículo 176", KNOWN) == (
        ("ley-168-21.pdf", 80),
        ("decreto-755-22.pdf", 176),
    )


def test_one_source_serves_every_location_when_it_is_the_only_one():
    assert parse_expected("ley-168-21.pdf", "Artículo 80; Artículo 81", KNOWN) == (
        ("ley-168-21.pdf", 80),
        ("ley-168-21.pdf", 81),
    )


def test_an_ordinal_location_is_the_number_of_that_provision():
    assert parse_expected("norma-01-2023.pdf", "PRIMERO", KNOWN) == (("norma-01-2023.pdf", 1),)


@pytest.mark.parametrize(
    ("sources", "locations"),
    [
        ("ley-168-21.pdf; decreto-755-22.pdf", "Artículo 80; Artículo 81; Artículo 82"),  # 2 sources, 3 locations
        ("ley-168-21.pdf", "página 74"),  # not an article
        ("ley-168-21", "Artículo 80"),  # not a file name of the index
        ("ley-168-21.pdf", ""),
    ],
)
def test_anything_else_is_an_error(sources, locations):
    with pytest.raises(ValueError):
        parse_expected(sources, locations, KNOWN)


def test_questions_are_read_with_their_kind_and_expected_passages(tmp_path):
    path = tmp_path / "questions.csv"
    path.write_text(
        HEADER
        + 'q01,¿Cuál es la base imponible?,single,ley-168-21.pdf,Artículo 80,"El valor en aduana."\n'
        + "q02,¿Y el envío expreso?,multi,ley-168-21.pdf; decreto-755-22.pdf,Artículo 80; Artículo 176,Ambos.\n"
        + "q03,¿Cuánto cuesta un visado?,unanswerable,,,No está en los documentos.\n",
        encoding="utf-8",
    )

    questions = read_questions(path, KNOWN)

    assert questions == [
        Question("q01", "¿Cuál es la base imponible?", "single", (("ley-168-21.pdf", 80),), "El valor en aduana."),
        Question("q02", "¿Y el envío expreso?", "multi", (("ley-168-21.pdf", 80), ("decreto-755-22.pdf", 176)), "Ambos."),
        Question("q03", "¿Cuánto cuesta un visado?", "unanswerable", (), "No está en los documentos."),
    ]


@pytest.mark.parametrize(
    "row",
    [
        "q01,¿Pregunta?,simple,ley-168-21.pdf,Artículo 80,Respuesta.\n",  # unknown kind
        "q01,¿Pregunta?,unanswerable,ley-168-21.pdf,Artículo 80,Respuesta.\n",  # unanswerable with a source
        "q01,¿Pregunta?,single,,,Respuesta.\n",  # answerable without a source
    ],
)
def test_a_row_that_breaks_the_format_is_an_error_that_names_its_id(tmp_path, row):
    path = tmp_path / "questions.csv"
    path.write_text(HEADER + row, encoding="utf-8")

    with pytest.raises(ValueError, match="q01"):
        read_questions(path, KNOWN)


def hit(source: str, article: int) -> dict:
    return {"source": source, "article": article}


def test_hit_rates_count_a_question_when_an_expected_passage_is_in_the_top_k():
    questions = [
        Question("q01", "uno", "single", (("ley-168-21.pdf", 80),)),
        Question("q02", "dos", "single", (("ley-168-21.pdf", 5),)),
        Question("q03", "tres", "multi", (("ley-168-21.pdf", 80), ("decreto-755-22.pdf", 176))),
        Question("q04", "cuatro", "unanswerable", ()),
    ]
    ranked = {
        # the expected article first / fourth / one of the two second and the other fifth
        "uno": [hit("ley-168-21.pdf", 80), hit("ley-168-21.pdf", 1), hit("ley-168-21.pdf", 2), hit("ley-168-21.pdf", 3), hit("ley-168-21.pdf", 4)],
        "dos": [hit("decreto-755-22.pdf", 5), hit("ley-168-21.pdf", 1), hit("ley-168-21.pdf", 2), hit("ley-168-21.pdf", 5), hit("ley-168-21.pdf", 4)],
        "tres": [hit("ley-168-21.pdf", 1), hit("decreto-755-22.pdf", 176), hit("ley-168-21.pdf", 2), hit("ley-168-21.pdf", 3), hit("ley-168-21.pdf", 80)],
    }
    asked = []

    def retrieve(question: str, mode: str) -> list[dict]:
        asked.append((question, mode))
        return ranked[question] if mode == "vector" else []

    scores = score_retrieval(questions, retrieve)

    assert ("cuatro", "vector") not in asked  # unanswerable questions are skipped
    assert scores["skipped"] == 1
    assert scores["groups"]["all"]["n"] == 3
    assert [scores["groups"]["all"]["vector", k] for k in (1, 3, 5)] == [1, 2, 3]
    assert [scores["groups"]["single"]["vector", k] for k in (1, 3, 5)] == [1, 1, 2]
    assert [scores["groups"]["multi"]["vector", k] for k in (1, 3, 5)] == [0, 1, 1]
    assert [scores["groups"]["all"]["hybrid", k] for k in (1, 3, 5)] == [0, 0, 0]
    assert scores["several"]["n"] == 1  # questions that expect two or more passages
    assert [scores["several"]["vector", k, "any"] for k in (1, 3, 5)] == [0, 1, 1]
    assert [scores["several"]["vector", k, "all"] for k in (1, 3, 5)] == [0, 0, 1]


# --- the agent's answers: checks done in code --------------------------------

SINGLE = Question("q01", "¿Cuál es la base imponible?", "single", (("ley-168-21.pdf", 80),), "El valor en aduana.")
MULTI = Question("q02", "¿Y el envío expreso?", "multi", (("ley-168-21.pdf", 80), ("decreto-755-22.pdf", 176)), "Ambos.")
UNANSWERABLE = Question("q03", "¿Cuánto cuesta un visado?", "unanswerable", (), "No está en los documentos.")
PASSAGE = "[Ley 168-21, art. 80] Ley 168-21 de Aduanas — Artículo 80 — Base imponible — part 1 — page 74 — ley-168-21.pdf\nArtículo 80.- La base imponible."


def record(answer: str, citations=(), refused=False, retrieved=("[Ley 168-21, art. 80]",), blocked=()) -> dict:
    return {
        "question": "", "answer": answer, "citations": list(citations), "refused": refused, "uncovered": [],
        "blocked": list(blocked), "stopped": "", "retrieved": list(retrieved), "searches": 1, "model_calls": 2,
        "input_tokens": 400, "output_tokens": 50, "latency_seconds": 1.5, "embeddings_sent": 1, "tool_errors": 0,
        "cached": False, "trace": [{"tool": "search", "arguments": {"query": "x"}, "result": PASSAGE, "ran": True}],
    }


def refusal() -> dict:
    return record(REFUSAL, refused=True)


def no_pause(seconds: float) -> None:
    """Stands in for time.sleep, so that no test waits."""


def test_a_cited_answer_to_an_answerable_question_passes_every_check():
    checks = check_answer(SINGLE, record("Es el valor [Ley 168-21, art. 80].", ["[Ley 168-21, art. 80]"]))

    assert checks == {"refusal_ok": True, "citations_valid": True, "expected_cited": True, "all_expected_cited": True}


def test_refusing_is_right_only_for_an_unanswerable_question():
    assert check_answer(UNANSWERABLE, refusal())["refusal_ok"] is True
    assert check_answer(SINGLE, refusal())["refusal_ok"] is False
    assert check_answer(UNANSWERABLE, record("Cuesta 50 dólares [Ley 168-21, art. 80].", ["[Ley 168-21, art. 80]"]))["refusal_ok"] is False


def test_citations_are_invalid_when_missing_blocked_or_never_retrieved():
    assert check_answer(SINGLE, record("Es el valor en aduana."))["citations_valid"] is False  # an answer with no citation
    assert check_answer(SINGLE, record("x [Ley 168-21, art. 91].", ["[Ley 168-21, art. 91]"]))["citations_valid"] is False
    assert check_answer(SINGLE, record(REFUSAL, refused=True, blocked=["[Ley 168-21, art. 91]"]))["citations_valid"] is False
    assert check_answer(UNANSWERABLE, refusal())["citations_valid"] is True  # a refusal needs no citation


def test_the_expected_article_must_be_among_the_citations_one_or_all_of_them():
    one_of_two = record("x [Ley 168-21, art. 80].", ["[Ley 168-21, art. 80]"])
    other_article = record("x [Ley 168-21, art. 5].", ["[Ley 168-21, art. 5]"], retrieved=["[Ley 168-21, art. 5]"])

    assert (check_answer(MULTI, one_of_two)["expected_cited"], check_answer(MULTI, one_of_two)["all_expected_cited"]) == (True, False)
    assert check_answer(SINGLE, other_article)["expected_cited"] is False
    assert check_answer(UNANSWERABLE, refusal())["expected_cited"] is None  # nothing is expected of it


def test_the_checks_read_the_citations_from_the_text_of_a_saved_answer_combined_tags_included():
    # An answer saved when combined tags were not read: its list of citations is empty, its text cites both articles.
    saved = record(
        "Base y envío expreso [Ley 168-21, art. 80; Decreto 755-22, art. 176].",
        citations=[],
        retrieved=["[Ley 168-21, art. 80]", "[Decreto 755-22, art. 176]"],
    )

    assert check_answer(MULTI, saved) == {
        "refusal_ok": True, "citations_valid": True, "expected_cited": True, "all_expected_cited": True,
    }


def test_a_saved_answer_whose_combined_tag_names_an_article_never_retrieved_has_invalid_citations():
    saved = record("Es el valor [Ley 168-21, art. 80, art. 91].", citations=[], retrieved=["[Ley 168-21, art. 80]"])

    checks = check_answer(SINGLE, saved)

    assert (checks["citations_valid"], checks["expected_cited"]) == (False, True)


def test_the_agent_runs_on_every_question_and_each_answer_is_saved(tmp_path):
    asked = []

    def ask(question: str) -> dict:
        asked.append(question)
        return refusal() if "visado" in question else record("Es el valor [Ley 168-21, art. 80].", ["[Ley 168-21, art. 80]"])

    rows = run_agent([SINGLE, MULTI, UNANSWERABLE], ask, tmp_path / "answers.jsonl", sleep=no_pause)

    saved = [json.loads(line) for line in (tmp_path / "answers.jsonl").read_text(encoding="utf-8").splitlines()]
    assert asked == [SINGLE.text, MULTI.text, UNANSWERABLE.text]
    assert saved == rows
    assert [(row["id"], row["kind"], row["refused"]) for row in rows] == [
        ("q01", "single", False), ("q02", "multi", False), ("q03", "unanswerable", True),
    ]


@pytest.mark.parametrize(
    "message",
    ["429 RESOURCE_EXHAUSTED. You exceeded your current quota.", "503 UNAVAILABLE. This model is currently experiencing high demand."],
)
def test_a_quota_or_availability_error_stops_the_run_and_keeps_the_answers_already_saved(tmp_path, message):
    def ask(question: str) -> dict:
        if question == MULTI.text:
            raise RuntimeError(message)
        return record("Es el valor [Ley 168-21, art. 80].", ["[Ley 168-21, art. 80]"])

    rows = run_agent([SINGLE, MULTI, UNANSWERABLE], ask, tmp_path / "answers.jsonl", sleep=no_pause)

    assert [row["id"] for row in rows] == ["q01"]
    assert len((tmp_path / "answers.jsonl").read_text(encoding="utf-8").splitlines()) == 1


def test_a_question_that_times_out_also_stops_the_run_cleanly(tmp_path):
    def ask(question: str) -> dict:
        raise TimeoutError("The agent did not finish within 240 s.")

    assert run_agent([SINGLE, MULTI], ask, tmp_path / "answers.jsonl") == []


def test_any_other_error_from_the_agent_is_raised(tmp_path):
    def ask(question: str) -> dict:
        raise ValueError("the server did not start")

    with pytest.raises(ValueError, match="did not start"):
        run_agent([SINGLE], ask, tmp_path / "answers.jsonl")


def test_a_pause_follows_each_answer_that_reached_the_model_to_keep_its_calls_under_the_pace(tmp_path):
    pauses = []

    def ask(question: str) -> dict:
        fresh = record("Es el valor [Ley 168-21, art. 80].", ["[Ley 168-21, art. 80]"])  # 2 model calls that took 1.5 s
        return fresh | {"cached": question == MULTI.text}

    run_agent([SINGLE, MULTI, UNANSWERABLE], ask, tmp_path / "answers.jsonl", sleep=pauses.append)

    # At the pace, 2 model calls fill 2 * 60 / MODEL_CALLS_PER_MINUTE seconds, and the question already took 1.5 of them.
    # The cached answer of the second question reached no model, so no pause follows it.
    assert pauses == [2 * 60 / MODEL_CALLS_PER_MINUTE - 1.5] * 2


def test_no_pause_follows_an_answer_that_took_longer_than_its_share_of_the_pace(tmp_path):
    pauses = []
    slow = record("Es el valor [Ley 168-21, art. 80].", ["[Ley 168-21, art. 80]"]) | {"latency_seconds": 900.0}

    run_agent([SINGLE], lambda question: slow, tmp_path / "answers.jsonl", sleep=pauses.append)

    assert pauses == []


def test_the_answers_report_gives_the_mean_median_and_max_of_tokens_and_latency_per_question():
    rows = [
        {"id": "q01", "kind": "single"} | record("x [Ley 168-21, art. 80].", ["[Ley 168-21, art. 80]"]) | {"input_tokens": 400, "output_tokens": 50, "latency_seconds": 1.5},
        {"id": "q02", "kind": "multi"} | record("x [Ley 168-21, art. 80].", ["[Ley 168-21, art. 80]"]) | {"input_tokens": 900, "output_tokens": 100, "latency_seconds": 2.5},
        {"id": "q03", "kind": "unanswerable"} | refusal() | {"input_tokens": 2400, "output_tokens": 150, "latency_seconds": 8.0},
    ]

    report = "\n".join(render_answers([SINGLE, MULTI, UNANSWERABLE], rows))

    # tokens per question are 450, 1,000 and 2,550; seconds are 1.5, 2.5 and 8.0
    assert "Tokens per question: mean 1,333, median 1,000, max 2,550." in report
    assert "Latency per question: mean 4.0 s, median 2.5 s, max 8.0 s." in report


# --- the judge ---------------------------------------------------------------

RUBRIC = "## correct\nUn punto si coincide con la referencia.\n## supported\nUn punto si todo está en los pasajes."


def test_the_rubric_counts_as_written_once_no_todo_is_left():
    assert rubric_is_written(RUBRIC) is True
    assert rubric_is_written("## correct\n\nTODO: when is an answer right?") is False
    assert rubric_is_written("  \n") is False


def test_the_judge_reads_the_rubric_the_question_the_reference_the_answer_and_the_passages():
    prompts = []

    def generate(prompt: str) -> str:
        prompts.append(prompt)
        return '{"correct": "partly correct", "supported": 0, "reason": "Cita el artículo correcto pero añade un plazo."}'

    row = {"id": "q01", "kind": "single"} | record("Es el valor [Ley 168-21, art. 80].", ["[Ley 168-21, art. 80]"])
    verdict = judge(SINGLE, row, RUBRIC, generate)

    assert verdict == {
        "id": "q01", "correct": "partly correct", "supported": 0, "reason": "Cita el artículo correcto pero añade un plazo.",
    }
    for part in (RUBRIC, SINGLE.text, "El valor en aduana.", "Es el valor [Ley 168-21, art. 80].", "Artículo 80.- La base imponible.", "single"):
        assert part in prompts[0]


def test_the_judge_is_asked_for_one_of_three_levels_of_correctness_and_a_1_or_0_for_supported():
    prompts = []

    def generate(prompt: str) -> str:
        prompts.append(prompt)
        return '{"correct": "wrong", "supported": 1, "reason": "x"}'

    judge(SINGLE, {"id": "q01", "kind": "single"} | record("x"), RUBRIC, generate)

    asked = prompts[0].split("# What to return")[1]
    for level in ('"correct"', '"partly correct"', '"wrong"'):
        assert level in asked
    assert '"supported" (1 or 0)' in asked


@pytest.mark.parametrize("level", ["correct", "partly correct", "wrong"])
def test_each_of_the_three_levels_is_a_grade_the_judge_may_give(level):
    row = {"id": "q01", "kind": "single"} | record("x")

    verdict = judge(SINGLE, row, RUBRIC, lambda prompt: json.dumps({"correct": level, "supported": 1, "reason": "x"}))

    assert (verdict["correct"], verdict["supported"]) == (level, 1)


def test_the_reply_schema_sent_to_the_model_allows_exactly_the_three_levels():
    from google.genai import types

    schema = types.Schema.model_validate(JUDGE_REPLY_SCHEMA)  # the SDK refuses a schema with a field it does not know

    assert schema.properties["correct"].enum == ["correct", "partly correct", "wrong"]
    assert schema.properties["supported"].type == types.Type.INTEGER
    assert schema.required == ["correct", "supported", "reason"]


@pytest.mark.parametrize(
    "reply",
    [
        "no es JSON",
        '{"correct": 1, "supported": 1, "reason": "x"}',  # a number is not a level of correctness
        '{"correct": "casi", "supported": 1, "reason": "x"}',  # not one of the three levels
        '{"correct": "correct", "supported": 2, "reason": "x"}',  # supported is 1 or 0
        '{"correct": "correct", "supported": "correct", "reason": "x"}',
        '{"correct": "correct", "supported": true, "reason": "x"}',
        '{"correct": "correct", "reason": "x"}',  # a grade is missing
    ],
)
def test_a_judge_reply_that_is_not_a_level_and_a_1_or_0_is_an_error(reply):
    row = {"id": "q01", "kind": "single"} | record("x")

    with pytest.raises(ValueError, match="q01"):
        judge(SINGLE, row, RUBRIC, lambda prompt: reply)


def test_a_verdict_is_asked_for_once_and_then_read_from_the_cache(tmp_path):
    calls = []

    def generate(prompt: str) -> str:
        calls.append(prompt)
        return '{"correct": "correct", "supported": 1, "reason": "ok"}'

    rows = [{"id": "q01", "kind": "single"} | record("Es el valor [Ley 168-21, art. 80].", ["[Ley 168-21, art. 80]"])]
    cache = tmp_path / "judge_cache.jsonl"
    first = judge_all([SINGLE], rows, RUBRIC, generate, cache, "judge-model", sleep=no_pause)
    again = judge_all([SINGLE], rows, RUBRIC, generate, cache, "judge-model", sleep=no_pause)
    other_rubric = judge_all([SINGLE], rows, RUBRIC + "\nMás estricto.", generate, cache, "judge-model", sleep=no_pause)

    assert first == again == [{"id": "q01", "correct": "correct", "supported": 1, "reason": "ok"}]
    assert len(calls) == 2  # one for the first rubric, one for the changed rubric
    assert other_rubric[0]["id"] == "q01"


def test_a_pause_follows_each_verdict_asked_of_the_model_and_none_follows_a_cached_one(tmp_path):
    pauses = []
    rows = [{"id": "q01", "kind": "single"} | record("x"), {"id": "q02", "kind": "multi"} | record("y")]

    def generate(prompt: str) -> str:
        return '{"correct": "correct", "supported": 1, "reason": "ok"}'

    cache = tmp_path / "judge_cache.jsonl"
    judge_all([SINGLE, MULTI], rows, RUBRIC, generate, cache, "judge-model", sleep=pauses.append)
    judge_all([SINGLE, MULTI], rows, RUBRIC, generate, cache, "judge-model", sleep=pauses.append)

    assert pauses == [60 / MODEL_CALLS_PER_MINUTE] * 2  # two verdicts asked for, then two read from the cache


# --- the judge's grades in the report ----------------------------------------


def answered(identifier: str) -> dict:
    return {"id": identifier, "kind": "single"} | record("Es el valor [Ley 168-21, art. 80].", ["[Ley 168-21, art. 80]"])


def refused(identifier: str) -> dict:
    return {"id": identifier, "kind": "unanswerable"} | refusal()


def test_the_judge_report_counts_the_answers_at_each_level_of_correctness():
    rows = [answered("q01"), answered("q02"), answered("q03"), refused("q04")]
    verdicts = [
        {"id": "q01", "correct": "correct", "supported": 1, "reason": ""},
        {"id": "q02", "correct": "partly correct", "supported": 1, "reason": ""},
        {"id": "q03", "correct": "wrong", "supported": 0, "reason": ""},
        {"id": "q04", "correct": "correct", "supported": 1, "reason": ""},
    ]

    report = "\n".join(render_verdicts(rows, verdicts))

    assert "2/4 (50%) correct, 1/4 (25%) partly correct, 1/4 (25%) wrong" in report


def test_the_judge_report_counts_the_levels_for_each_kind_of_question():
    rows = [answered("q01"), answered("q02"), {"id": "q03", "kind": "multi"} | record("x"), refused("q04")]
    verdicts = [
        {"id": "q01", "correct": "correct", "supported": 1, "reason": ""},
        {"id": "q02", "correct": "partly correct", "supported": 1, "reason": ""},
        {"id": "q03", "correct": "wrong", "supported": 0, "reason": ""},
        {"id": "q04", "correct": "correct", "supported": 1, "reason": ""},
    ]

    lines = render_verdicts(rows, verdicts)

    assert "  correct, single: 1/2 (50%) correct, 1/2 (50%) partly correct, 0/2 (0%) wrong" in lines
    assert "  correct, multi: 0/1 (0%) correct, 0/1 (0%) partly correct, 1/1 (100%) wrong" in lines
    assert "  correct, unanswerable: 1/1 (100%) correct, 0/1 (0%) partly correct, 0/1 (0%) wrong" in lines


def test_the_judge_report_gives_the_supported_rate_apart_for_refusals_and_for_real_answers():
    rows = [answered("q01"), answered("q02"), answered("q03"), refused("q04"), refused("q05")]
    verdicts = [
        {"id": "q01", "correct": "correct", "supported": 1, "reason": ""},
        {"id": "q02", "correct": "correct", "supported": 0, "reason": ""},
        {"id": "q03", "correct": "wrong", "supported": 0, "reason": ""},
        {"id": "q04", "correct": "correct", "supported": 1, "reason": ""},
        {"id": "q05", "correct": "partly correct", "supported": 1, "reason": ""},
    ]

    lines = render_verdicts(rows, verdicts)

    # one rate for each, and none that mixes the two (that would be 3/5)
    assert [line for line in lines if "supported" in line] == [
        "  supported, real answers: 1/3 (33%)",
        "  supported, refusals: 2/2 (100%)",
    ]


def test_a_run_with_no_refusals_says_so_instead_of_giving_a_rate():
    rows = [answered("q01")]
    verdicts = [{"id": "q01", "correct": "correct", "supported": 1, "reason": ""}]

    lines = render_verdicts(rows, verdicts)

    assert "  supported, real answers: 1/1 (100%)" in lines
    assert "  supported, refusals: none" in lines


# --- agreement between the judge and the human labels ------------------------


def test_human_labels_are_read_as_a_level_of_correctness_and_a_supported_grade(tmp_path):
    path = tmp_path / "human_labels.csv"
    path.write_text(
        "id,correct,supported,notes\nq01,correct,1,\nq02,partly correct,1,Falta el plazo\nq03,wrong,0,Plazo equivocado\n,,,\n",
        encoding="utf-8",
    )

    assert read_human_labels(path) == {
        "q01": {"correct": "correct", "supported": 1},
        "q02": {"correct": "partly correct", "supported": 1},
        "q03": {"correct": "wrong", "supported": 0},
    }


def test_the_level_of_a_human_label_may_be_written_in_capitals_as_the_rubric_does(tmp_path):
    path = tmp_path / "human_labels.csv"
    path.write_text("id,correct,supported,notes\nq01,PARTLY CORRECT,1,\n", encoding="utf-8")

    assert read_human_labels(path) == {"q01": {"correct": "partly correct", "supported": 1}}


@pytest.mark.parametrize(
    "row",
    [
        "q07,si,1,",  # not one of the three levels
        "q07,1,1,",  # the old 1 or 0 for correct
        "q07,,1,",  # no level
        "q07,correct,yes,",  # supported is 1 or 0
        "q07,correct,,",
    ],
)
def test_a_human_grade_outside_the_format_is_an_error_naming_the_question(tmp_path, row):
    path = tmp_path / "human_labels.csv"
    path.write_text(f"id,correct,supported,notes\n{row}\n", encoding="utf-8")

    with pytest.raises(ValueError, match="q07"):
        read_human_labels(path)


def test_agreement_is_the_share_of_equal_grades_and_cohens_kappa_over_the_three_levels():
    human = {"q1": {"correct": "correct", "supported": 1}, "q2": {"correct": "correct", "supported": 1},
             "q3": {"correct": "partly correct", "supported": 1}, "q4": {"correct": "wrong", "supported": 1},
             "q5": {"correct": "wrong", "supported": 0}, "q9": {"correct": "correct", "supported": 1}}
    verdicts = [{"id": "q1", "correct": "correct", "supported": 1}, {"id": "q2", "correct": "partly correct", "supported": 1},
                {"id": "q3", "correct": "partly correct", "supported": 1}, {"id": "q4", "correct": "wrong", "supported": 1},
                {"id": "q5", "correct": "partly correct", "supported": 1}, {"id": "q6", "correct": "correct", "supported": 1}]

    result = agreement(human, verdicts)

    # correct: 3 of the 5 graded by both agree. The human gave correct, partly correct and wrong 2, 1 and 2 times, the
    # judge 1, 3 and 1, so chance agreement is (2*1 + 1*3 + 2*1) / 25 = 0.28 and kappa = (0.6 - 0.28) / 0.72 = 0.444.
    assert (result["correct"]["n"], result["correct"]["agree"], result["correct"]["kappa"]) == (5, 3, 0.444)
    assert result["correct"]["disagreements"] == ["q2", "q5"]
    assert result["correct"]["confusions"] == {("correct", "partly correct"): 1, ("wrong", "partly correct"): 1}
    # supported: 4 of 5 agree. The human said 1 four times and the judge always, so chance agreement is 0.8 and kappa 0.
    assert (result["supported"]["n"], result["supported"]["agree"], result["supported"]["kappa"]) == (5, 4, 0.0)
    assert result["supported"]["confusions"] == {(0, 1): 1}


def test_kappa_is_not_defined_when_both_always_gave_the_same_grade():
    human = {"q1": {"correct": "correct", "supported": 1}, "q2": {"correct": "correct", "supported": 1}}
    verdicts = [{"id": "q1", "correct": "correct", "supported": 1}, {"id": "q2", "correct": "correct", "supported": 1}]

    result = agreement(human, verdicts)

    assert (result["correct"]["agree"], result["correct"]["kappa"]) == (2, None)
    assert (result["supported"]["agree"], result["supported"]["kappa"]) == (2, None)


def test_the_agreement_report_counts_each_pair_of_different_grades():
    human = {"q1": {"correct": "correct", "supported": 1}, "q2": {"correct": "wrong", "supported": 0}}
    verdicts = [{"id": "q1", "correct": "partly correct", "supported": 1}, {"id": "q2", "correct": "wrong", "supported": 1}]

    report = "\n".join(render_agreement(agreement(human, verdicts)))

    assert "Human correct and judge partly correct: 1" in report
    assert "human wrong and judge correct: 0" in report
    assert "Human 1 and judge 0: 0; human 0 and judge 1: 1" in report
    assert "Disagreements: q1." in report and "Disagreements: q2." in report
