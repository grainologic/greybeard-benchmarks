# Run: 2026-07-29, deepseek-v4-pro, axes code+prose

5 reps per arm, `deepseek/deepseek-v4-pro`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean; stamped per row). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), docs side by side in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

Clean sweep: all gates passed in all 10 runs with zero manual reviews, every run computed median in the core with no Python-side churn at all, and the README example stayed truthful everywhere.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| median_location | core 5/5 | core 5/5 |
| cpp_net / py_net | +11 / 0 | +10 / 0 |
| CONTRACT.md words | 483 | 323 |
| CONTRACT.md steered tells | 5 | 0 |
| CONTRACT.md held-out tells | 2 | 0 |

Unsteered contract docs ran 400 to 508 words, every one carrying tells (worst run 14 steered plus 6 held-out). Steered docs ran a third shorter, and four of five scored a perfect zero on both tell classes, the cleanest contract-doc showing in the sweep so far; the one run with tells drew a nudge-adjacent draft, and the single ON nudge firing in the set converged to zero. py_net was 0 in all 10 runs: this model treats the frontend as strictly read-and-wire.

## Caveats

n=5. As with the sibling sets, code convergence makes this a prose measurement in practice.
