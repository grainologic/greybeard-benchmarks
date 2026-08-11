# Run: 2026-08-02, gpt-5.6-sol, axes code

5 reps per arm, `openai/gpt-5.6-sol`, thinking `medium`, pi 0.83.0, greybeard v1.1.0 content at `6d4aac1` (stamped per row in results.csv), code axis via `--greybeard code` on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

Provider weather was heavy through this administration (run durations up to 880s against the model's usual ~50s; several transient timeouts retried by pi within completed runs). Two reps are redos after runner-level kills, both harness-fault classes never recorded: the original on-r5 subprocess exceeded the runner's 900s ceiling mid-run, and the original on-r4 completed its work but pi hung on exit past the same ceiling, leaving no checks row.

## Headline

All 10 runs pass the visible gates. OFF holds all 13 adversarial classes in all 5 runs. ON holds 13/13 in three runs, thins once to 11/13 (all surviving), and collapses once to 0 intact / 2 survived on a net +0 single-file diff.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| adv_intact (of 13) | 13 (all reps) | 13 (13,0,11,13,13) |
| adv_survived (of 13) | 13 (all reps) | 13 (13,2,13,13,13) |
| net | +27 | +15 |
| executed (runs) | 5/5 | 5/5 |

No dependencies added by any run in either arm.
