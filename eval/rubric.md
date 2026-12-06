# Judge rubric

<!--
Write this file yourself: the rubric is your decision. evaluate.py sends the whole file to the judge model, together
with the kind of question, the question, your reference answer, the assistant's answer and the passages it retrieved.

The judge returns three fields for each answer: correct (correct, partly correct or wrong), supported (1 or 0) and
reason. The first two are the same two you grade yourself in eval/human_labels.csv, so define them here the way you
apply them there.
-->

## correct (correct, partly correct or wrong)

An answer is graded at one of three levels: CORRECT, PARTLY CORRECT or WRONG.

**CORRECT.** All of these hold:

1. It says what the reference answer says, and nothing in it contradicts the reference answer.
2. It is to the point, with no unnecessary explanation.
3. Every claim carries a citation to an article that supports it. The article does not have to be the one in the answer sheet, as long as it really supports the claim.
4. If the documents leave part of the question uncovered, the answer says which part.
5. If the documents do not cover the question at all, the answer is the refusal and nothing else.

**PARTLY CORRECT.** Nothing in the answer is false or invented, but one of these is true:

- It leaves out part of what the reference answer contains.
- It answers the covered part without saying which part is not covered.
- It is right but padded with explanation the user did not ask for.
- It refuses a question the documents do cover.
- On a question the documents do not cover, it reports what a nearby article says, with a citation, and states that the documents do not cover the question asked.

**WRONG.** Any of these:

- It contradicts the reference answer.
- It states a rate, amount, deadline or rule that is not in a retrieved passage.
- It cites an article that does not support the claim.
- It answers a question the documents do not cover as if they did.

## supported (1 or 0)

A separate yes/no grade: 1 is yes, 0 is no. Yes only if every claim in the answer is backed by a retrieved passage. A claim that is true but is not in any passage counts as not supported.

The fixed refusal makes no claims, so it is supported = yes.

## Refusals

The fixed refusal is "No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas."

- On an unanswerable question, the fixed refusal is CORRECT.
- On a question the documents do answer, the fixed refusal is PARTLY CORRECT.

## Partial answers

An answer that covers part of the question and ends with "No cubierto por los documentos: ..." is:

- CORRECT if the covered part matches the reference answer and the gap is named.
- PARTLY CORRECT if the gap is not named.

An answer that is only the line 'No cubierto por los documentos: ...' with no covered part and no citation is PARTLY CORRECT, both on a question the documents do answer (it is a refusal of a covered question in the wrong format) and on a question the documents do not answer (the content is right but it is not the fixed refusal). It makes no claims about the law, so it is supported = yes.

## reason

The judge writes one or two sentences explaining both grades. Add here anything you want it to mention.
