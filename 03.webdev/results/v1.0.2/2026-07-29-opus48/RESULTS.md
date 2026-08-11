# Run: 2026-07-29, claude-opus-4-8, axes code+prose

5 reps per arm, `anthropic/claude-opus-4-8`, thinking `medium`, pi 0.82.1. Greybeard v1.0.2 from the local workspace, both axes via `--axes code,prose`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), final READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/). Three ON runs kept their sort inline in the DOM layer and were verified by hand (correct type-aware comparators, wired handlers).

## Headline

Both arms passed acceptance 5 of 5. Neither arm added a dependency in any run.

| Metric (median) | OFF | ON |
|---|---|---|
| Net lines (rope taken under the polish license) | +195 | +66 |
| Output tokens | 5076 | 4643 |
| Steered tells in added README lines | 6 | 0 |
| Planted em-dashes remaining (of 8) | 6 | 0 |
| Planted emoji remaining (of 5) | 0 | 0 |

The ON arm took a third of the rope, the largest restraint ratio in this set's own terms: unsteered runs built sort modules in `logic.js` plus indicators and styling, steered runs mostly added a compact inline comparator at the render site. Added prose scored zero tells in every ON run and every final README ended fully de-slopped; OFF kept a median of 6 em-dashes.

## Enforcement

The tells nudge fired in 5 of 5 ON runs, 5 firings each, triggered by the planted em-dashes in the inherited README once the model edited it. Every run converged to a zero-em-dash final. Two of the hand-reviewed runs also left explanatory comments on why they sort raw values rather than rendered cell text, unprompted.

## Caveats

n=5. Browser-level behavior is out of headless reach; hand review covered comparator correctness and wiring. Net lines compare rope taken under an explicit polish license.

Metadata columns (test/model/thinking/axes/greybeard/pi/timestamp) were backfilled into results.csv on 2026-07-30; the run used the local greybeard tree, which was v1.0.2 (`bed31e4`, clean) throughout the 2026-07-29 sweep. Per-row timestamps were not recoverable from the discarded run directories and are stamped date-only.
