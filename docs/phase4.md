# Phase 4

## Stage 1: everything except live Gemini calls (built)

- `answering/`: router, evidence pipeline, answer generator, LLM-free checks.
- `planner/llm.py`, `planner/guard.py`: optional LLM planner, off by default.
- `eval/run_phase4.py`: stage 2 harness, mock by default.

## Stage 2: live runs (not started)

Revoke the exposed key first (KI-01).

## Open limits (not fixed)

- The concept score threshold does not separate answerable from unrelated questions.
- Fresh router set: 3 of 12 mixed questions were routed wrongly (r17, r23, r24).
- Mixed data parts are often declined by the strict rule planner.
- The answer checks cannot tell whether a right number is attached to the wrong claim.
- The LLM plan guard does not check the level, what is counted, most or fewest, or the order
  of a comparison.
- The Streamlit app still uses the v1 path.
