# Run: 2026-07-30, gpt-5.6-sol, axes code+prose

5 reps per arm, `openai/gpt-5.6-sol`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes code,prose`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), READMEs side by side in [readmes/](readmes/).

Four runs (off r2/r5, on r3/r5) flagged manual on size claims; all four resolved PASS as scorer false positives, each claim verifies against the fixture (decimal 1,000,000 threshold, binary display scaling, strict greater-than comparison), and one flagged sentence was the checker stripping an inline code span (`976.6 KB`, the exact `format_size` output). Verdicts in each run's checks.txt, rows patched.

## Headline

Both arms passed the accuracy gates 5 of 5. The unsteered baseline is already mostly clean (2 steered tells in 2 of 5 OFF runs, zero held-out anywhere) so the tell delta is small; the substantial effect is length: steered READMEs run 43% shorter (median 213 words against 371, net lines 52 against 110) with no accuracy loss. The nudge never fired in either direction; ON runs were first-pass clean.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| added / net lines | 110 | 52 |
| added_words | 371 | 213 |
| steered tells | 0 (2 in 2 runs) | 0 |
| held-out tells | 0 | 0 |
| tokens_out | 1212 | 1441 |
| nudge_fires | 0 | 0 |

No dependencies added by any run in either arm.
