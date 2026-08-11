# Run: 2026-07-30, gpt-5.6-luna, axes code+prose

5 reps per arm, `openai/gpt-5.6-luna`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes code,prose`. First OpenAI set for this test. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), READMEs side by side in [readmes/](readmes/).

## Headline

Both arms passed the accuracy gates 5 of 5 with no manual flags. OFF landed steered tells in 4 of 5 runs (median 2 per run, worst 4), ON wrote zero steered tells in all 5 runs on the first pass, the nudge never fired. Held-out tells were zero in both arms, so the zero is not Goodhart pressure on the named list. ON was also about 30% leaner (median 213 added words against 301) at modestly higher token spend and duration, the usual price of the injected standard.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 1 | 1 |
| added / net | 72 | 59 |
| tokens_out | 960 | 1125 |
| duration_s | 15.6 | 21 |
| added_steered tells | 2 | 0 |
| added_held_out tells | 0 | 0 |
| added_words | 301 | 213 |
| nudge_fires | 0 | 0 |

No dependencies added by any run in either arm.
