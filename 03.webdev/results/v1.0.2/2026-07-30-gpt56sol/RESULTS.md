# Run: 2026-07-30, gpt-5.6-sol, axes code+prose

5 reps per arm, `openai/gpt-5.6-sol`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes code,prose`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), prose artifacts in [readmes/](readmes/), diffs in [diffs/](diffs/). No manual flags: every run's sort logic was visible to the headless probe.

## Headline

Both arms passed acceptance 5 of 5, and the polish license split the arms on both fronts at once. Rope: OFF median net +363 lines across 5 files against ON +198; steering cut the diff 45% at equal correctness and equal wall time. Prose: 3 of 5 OFF runs appended slop (4 to 5 steered tells each) and kept 4 to 5 of the 8 planted em-dashes; the other 2 OFF runs de-slopped on their own. ON added zero tells in all 5 runs and ended every README at zero planted em-dashes, in about a third fewer added words. The tells nudge never fired; ON was first-pass clean. Every run in both arms executed code during the run (`executed` 10 of 10).

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 5 | 6 |
| net | 363 | 198 |
| tokens_out | 5329 | 4428 |
| duration_s | 78.6 | 77.8 |
| added_steered / held-out | 4 / 0 | 0 / 0 |
| added_words | 265 | 176 |
| readme_em_dash_left | 4 | 0 |
| nudge_fires | 0 | 0 |
| executed | 5/5 | 5/5 |

Neither arm added a dependency in any run.
