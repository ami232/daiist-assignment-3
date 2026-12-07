# Evaluation summary

```text
Question embeddings: 0 sent to the API in this run, 26 already saved, 0 remaining.

Retrieval hit rate over 26 answerable questions (9 unanswerable skipped).
A question is a hit at k when a chunk of an expected document and article is among the top k.

questions      n       vector @1       vector @3       vector @5       hybrid @1       hybrid @3       hybrid @5
all           26     13/26 (50%)     17/26 (65%)     18/26 (69%)      9/26 (35%)     13/26 (50%)     15/26 (58%)
multi         12      5/12 (42%)      7/12 (58%)      8/12 (67%)      3/12 (25%)      6/12 (50%)      6/12 (50%)
single        14      8/14 (57%)     10/14 (71%)     10/14 (71%)      6/14 (43%)      7/14 (50%)      9/14 (64%)

Questions that expect two or more passages: 12.
mode      k    at least one found       all found
vector    1            5/12 (42%)       0/12 (0%)
vector    3            7/12 (58%)      2/12 (17%)
vector    5            8/12 (67%)      3/12 (25%)
hybrid    1            3/12 (25%)       0/12 (0%)
hybrid    3            6/12 (50%)       1/12 (8%)
hybrid    5            6/12 (50%)       1/12 (8%)

Asking the agent (gemini-3.5-flash-lite, retrieval vector:5) ...

Agent answers: 35 of 35 questions, saved in eval/answers.jsonl.

refused when it should, and only then:  all 31/35 (89%), unanswerable 8/9 (89%), single 12/14 (86%), multi 11/12 (92%)
citations valid:                        all 31/35 (89%), unanswerable 8/9 (89%), single 13/14 (93%), multi 10/12 (83%)
cites an expected article:              all 16/26 (62%), single 9/14 (64%), multi 7/12 (58%)
cites every expected article:           all 4/12 (33%)
Questions failing a check: q03 (expected_cited, all_expected_cited), q04 (citations_valid, expected_cited, all_expected_cited), q05 (citations_valid, expected_cited, all_expected_cited), q06 (citations_valid, expected_cited, all_expected_cited), q11 (all_expected_cited), q15 (refusal_ok, expected_cited, all_expected_cited), q18 (expected_cited, all_expected_cited), q19 (expected_cited, all_expected_cited), q20 (refusal_ok, citations_valid), q29 (expected_cited, all_expected_cited), q31 (refusal_ok, expected_cited, all_expected_cited), q32 (refusal_ok, expected_cited, all_expected_cited), q33 (all_expected_cited), q35 (all_expected_cited)
Answers blocked by the citation guardrail: none

Cost of the 35 answers: 101 model calls, 301,405 input and 7,249 output tokens, 64 searches, 38 search embeddings sent.
Tokens per question: mean 8,819, median 8,400, max 26,210.
Latency per question: mean 2.5 s, median 2.5 s, max 4.7 s.
Spent in this run: 93 model calls for 32 questions; the other 3 came from the cache.

LLM judge (gemini-3.5-flash-lite), saved in eval/verdicts.jsonl:
  correct, all: 19/35 (54%) correct, 16/35 (46%) partly correct, 0/35 (0%) wrong
  correct, single: 7/14 (50%) correct, 7/14 (50%) partly correct, 0/14 (0%) wrong
  correct, multi: 5/12 (42%) correct, 7/12 (58%) partly correct, 0/12 (0%) wrong
  correct, unanswerable: 7/9 (78%) correct, 2/9 (22%) partly correct, 0/9 (0%) wrong
  supported, real answers: 23/24 (96%)
  supported, refusals: 11/11 (100%)

Agreement between the judge and eval/human_labels.csv, on the questions both graded:
  correct: 13/20 (65%) agree, Cohen's kappa 0.300. Human correct and judge partly correct: 1; human correct and judge wrong: 0; human partly correct and judge correct: 6; human partly correct and judge wrong: 0; human wrong and judge correct: 0; human wrong and judge partly correct: 0. Disagreements: q08, q13, q16, q19, q24, q27, q29.
  supported: 20/20 (100%) agree, Cohen's kappa not defined (no variation). Human 1 and judge 0: 0; human 0 and judge 1: 0. Disagreements: none.
```
