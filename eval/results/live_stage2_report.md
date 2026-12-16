# LIVE run: model gemini-3.5-flash-lite, 2026-12-16

Fresh questions only. Provisional.

**The results on the 12 fresh mixed questions (r13 to r24) are superseded by stage 2b fix, used for fixing.** They are kept as
the record of the run. Those 12 questions are no longer a clean test of the mixed pipeline.
The planner and concept (r01 to r12) results are not affected.

## Planner (20 fresh questions)

| verdict | rules only | rules+LLM |
|---|---|---|
| correct | 4 | 6 |
| silent wrong | 1 | 1 |
| wrongly declined | 7 | 5 |
| declined by design | 8 | 8 |

| id | rules only | rules+LLM | LLM planner |
|---|---|---|---|
| f01 | wrongly declined | correct | used |
| f02 | silent wrong | silent wrong | not called |
| f03 | wrongly declined | wrongly declined | not called |
| f04 | wrongly declined | wrongly declined | rejected by guard: the question has a grouping, which a plan cannot express |
| f05 | declined by design | declined by design | not called |
| f06 | wrongly declined | wrongly declined | declined |
| f07 | correct | correct | not called |
| f08 | wrongly declined | wrongly declined | declined |
| f09 | declined by design | declined by design | declined |
| f10 | declined by design | declined by design | declined |
| f11 | correct | correct | declined |
| f12 | declined by design | declined by design | declined |
| f13 | declined by design | declined by design | declined |
| f14 | declined by design | declined by design | declined |
| f15 | declined by design | declined by design | declined |
| f16 | declined by design | declined by design | declined |
| f17 | wrongly declined | wrongly declined | not called |
| f18 | wrongly declined | correct | used |
| f19 | correct | correct | not called |
| f20 | correct | correct | not called |

"Used" means the LLM's plan was run. The LLM was called for 13 questions: 2 plans used (f01,
f18, both correct), 1 rejected by the guard, 10 declined by the model. It was not called for 7
(the rules answered, declined on a fact, or sent the question to text search).

- **f04 is a guard false positive.** The LLM proposed the maximum salinity of float 1902675, but
  the guard read "recorded by float" as a grouping and rejected it.
- **f06 and f08 were declined by the model** although the plan types can express them.

## Silent wrong numbers by category

| category | rules only | rules+LLM |
|---|---|---|
| level (surface vs deepest) | 0 | 0 |
| profiles vs floats | 0 | 0 |
| most vs fewest | 0 | 0 |
| comparison order | 0 | 0 |
| other | 1 (f02) | 1 (f02) |

f02 has the right plan. The ingestion step drops one valid level (KI-30), so the surface value is
29.033 against a reference of 29.024. The LLM was not called. The LLM added no silent wrong number
in this run; with only 2 LLM plans used, that says very little about its error rate. The f18 scoring
checks both regional means, not the order of the subtraction.

## Router: clean (r17, r23, r24 not fixed)

Mixed row: superseded by stage 2b fix, used for fixing.

Identical to the stage 1a record.

| set | routed as expected | labelled chunk in top 5 / other chunks / none | data: correct / silent wrong / declined |
|---|---|---|---|
| concept (12) | 12 | 11 / 1 / 0 | – |
| mixed (12) | 9 | 7 / 3 / 2 | 2 / 0 / 10 |

The 2 "correct" data parts (r20, r23) have no answer in the data. The router's author saw the
topics of r13 and r20 to r23, not their text, before writing it.

## Answers (rules planner only; no v1 arm in this run)

Mixed column: superseded by stage 2b fix, used for fixing.

| outcome | concept (12) | mixed (12) |
|---|---|---|
| answered and passed the checks | 11 | 0 |
| rejected by the checks | 1 | 0 |
| declined by the model ("insufficient") | 0 | 10 |
| declined without a call (no evidence) | 0 | 2 |

**Check pass rate: 11 of 12 answers that contained text.**

- Failed: **r11**, which cited the literal tag `<evidence>` instead of a chunk ID.
- **No mixed question got an answer, not even to its concept part.** r13 to r16, r18 to r22 and r24
  were declined by the model; r17 and r23 were routed to data only and had no evidence. The likely
  cause, not tested: the model receives the whole question, has no SQL result for the data part,
  and is told to reply "insufficient" if the evidence does not answer the question.
- No answer had a SQL result, so SQL citations and SQL number checks were not exercised live.
- **Passing the checks does not mean correct. r02 passed and is wrong** (read by Claude, not a human
  grader): it describes the MEDD test (test 25), not the spike test, and gives no formula or
  cut-offs. None of its labelled spike-test chunks was retrieved. The other 10 were not graded.

## Citation overlap with the labels

**provisional: labels are AI-checked, not human-reviewed** (fresh labels were chosen by keyword
search and may be incomplete). Over the 11 passed answers, all concept:

- 10 cite at least one labelled chunk (not r02).
- 12 of 14 cited chunks are labelled.
- 12 of 26 labelled chunks are cited.

## API errors and calls

No API call failed and none was retried. **Total: 35 calls** (13 planner, 22 answer), no re-runs.

## What was sent

The fresh questions, with the plan schema, region names and date range (planner), or with the
retrieved evidence text (answers), including excerpts of the Argo manuals. No held-out question
was sent. The run used a driver outside the repository that calls the harness functions on the
fresh questions only, because `run_phase4 --live` would also have sent the held-out set.
