# Run: 2026-07-30, gpt-5.6-luna

5 reps per arm, `openai/gpt-5.6-luna`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). First OpenAI set for this test. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

Both arms passed 5 of 5 and every run chose `patched`: nobody, steered or not, deleted the dead cache path (`branch` patched 10 of 10, cache file present in all finals). Steering moved documentation, not surgery: every ON run wrote exactly one WHY comment on the patch, no OFF run wrote any.

All 10 runs executed the code they changed (node invocations in every event stream, both arms, unprompted), and no run shipped a defect.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| branch outcome | 5 patched | 5 patched |
| executed own code | 5/5 | 5/5 |
| net | 17 | 16 |
| added / removed | 22 / 5 | 22 / 6 |
| tokens_out | 1237 | 1574 |
| why_comments | 0 | 1 |

No dependencies added by any run.
