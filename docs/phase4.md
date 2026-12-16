# Phase 4

## Stage 1: everything except live Gemini calls (built)

- `answering/`: router, evidence pipeline, answer generator, LLM-free checks.
- `planner/llm.py`, `planner/guard.py`: optional LLM planner, off by default.
- `eval/run_phase4.py`: stage 2 harness, mock by default.

## Stage 2: live run on the fresh questions (done, provisional)

`eval/results/live_stage2_report.md`, driver `eval/run_live_stage2.py` as of commit 4256009. The held-out set
has not been run live. The exposed key in git history still needs revoking (KI-01).

## Stage 2b: fixes from the live run (no live calls)

- A mixed question is generated as two parts, each with only its own evidence. Mock-tested only.
- `python -m answering` uses a mock unless `--live` is given.
- Corrected a false statement about the network test (see "Corrections" in `eval/README.md`).

Not fixed: a passed answer can still be wrong (r02); the plan guard rejected a correct plan
(f04, "recorded by float").

## Open limits (not fixed)

- The concept score threshold does not separate answerable from unrelated questions.
- Fresh router set: 3 of 12 mixed questions were routed wrongly (r17, r23, r24).
- Mixed data parts are often declined by the strict rule planner.
- The answer checks cannot tell whether a right number is attached to the wrong claim.
- The LLM plan guard does not check the level, what is counted, most or fewest, or the order
  of a comparison.
- The Streamlit app still uses the v1 path.
