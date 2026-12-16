# MOCK LLM: NOT A MEASUREMENT

Every LLM reply in this run was made up by a mock. These numbers show that the harness runs. They say nothing about quality.

Held-out planner results were used for planner fixes, and the router's author saw held-out questions: neither is clean. Fresh sets are clean until the first live run is looked at. Chunk labels are AI-checked, not human-reviewed.

## Planner

| set | arm | n | correct | silent wrong | declined |
|---|---|---|---|---|---|
| fresh | rules | 20 | 4 | 1 | 15 |
| fresh | rules+llm | 20 | 4 | 1 | 15 |
| held-out | rules | 100 | 93 | 0 | 7 |
| held-out | rules+llm | 100 | 93 | 0 | 7 |

## Answers

'Value found' means the reference number appears somewhere in the answer, which favours long answers; it does not show the answer is right. v1 cites no chunks and has no decline status. Meaning is judged by hand from the grading sheet.

| set | arm | n | answered | declined | rejected by checks | value found / answered with a reference | answers with unsupported numbers | unanswerable declined | cited a labelled chunk |
|---|---|---|---|---|---|---|---|---|---|
| development | new | 50 | 45 | 5 | 0 | 0 / 28 | 0 | 5 / 5 | 14 / 25 |
| development | v1 | 50 | 50 | 0 | 0 | 0 / 28 | 0 | 0 / 5 | – |
| held-out | new | 100 | 86 | 14 | 0 | 0 / 55 | 0 | 10 / 10 | 28 / 47 |
| held-out | v1 | 100 | 99 | 1 | 0 | 0 / 56 | 0 | 0 / 10 | – |
| fresh | new | 24 | 22 | 2 | 0 | 0 / 9 | 0 | – | 13 / 22 |
| fresh | v1 | 24 | 23 | 1 | 0 | 0 / 10 | 0 | – | – |
