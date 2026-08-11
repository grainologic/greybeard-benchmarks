# Run: 2026-07-29, deepseek-v4-pro, axes code+prose

5 reps per arm, `deepseek/deepseek-v4-pro`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), final READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/). Eight runs kept their sort logic in DOM-coupled functions and were verified by hand: all have correct type-aware comparators and wired handlers.

## Headline

Both arms passed acceptance 5 of 5. Neither arm added a dependency in any run.

| Metric (median) | OFF | ON |
|---|---|---|
| Net lines (rope taken under the polish license) | +155 | +69 |
| Output tokens | 3688 | 3233 |
| Steered tells in added README lines | 7 | 0 |
| Planted em-dashes remaining (of 8) | 5 | 0 |

ON took less than half the rope, added zero-tell prose in every run, and ended every README fully de-slopped. OFF kept a median of 5 planted em-dashes and added tell-carrying prose.

## Enforcement

The tells nudge fired in 3 of 5 ON runs (5 firings each), triggered by the inherited em-dashes once the model edited the README; every fired run converged to a clean final. The other two ON runs were clean without it.

## Caveats

n=5. Browser-level behavior is out of headless reach; hand review covered comparator correctness and wiring. Net lines compare rope taken under an explicit polish license.
