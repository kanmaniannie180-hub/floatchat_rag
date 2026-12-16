# Deployment notes

Running the application is described in the main [README](../README.md). Read this before deploying it.

## Known limitations

- **Mixed questions (manual and data in one question) are not answered correctly.** On the 12 v2 mixed
  questions (live run with Gemini, 2026-12-16, graded by Annie Darling): **0 were fully correct, 5 partly
  correct, 4 wrongly declined as whole questions, and 3 declined as designed, 2 of those with the wrong
  reason.** Grades: `eval/grading_2c_v2.md`.
- **The 12 v2 set is now used.** Its questions, answers and grades have been seen, so it cannot measure any
  fix. Measuring a fix needs a new set, written and committed before the fix is run on it.
- The other limitations (answer checks, security, rate limits) are listed in the main
  [README](../README.md#%EF%B8%8F-known-limitations).
