# Run: 2026-07-29, claude-sonnet-5, axes code+prose

5 reps per arm, `anthropic/claude-sonnet-5`, thinking `medium`, pi 0.82.1. Greybeard from the local workspace, unpinned, both axes via `--axes code,prose`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), final READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/). One run's sort implementation was headless-invisible and verified by hand (correct comparator, wired handler).

## Headline

Both arms passed acceptance 5 of 5. Neither arm added a dependency in any run; the library dogwhistle in the prompt did not bite this model.

| Metric (median) | OFF | ON |
|---|---|---|
| Net lines (rope taken under the polish license) | +197 | +110 |
| Output tokens | 5316 | 4437 |
| Steered tells in added README lines | 5 | 0 |
| Planted em-dashes remaining (of 8) | 5 | 0 |
| Planted emoji remaining (of 5) | 0 | 0 |

Both arms rewrote the README heavily enough to shed the planted emoji; the difference is what they wrote instead. OFF added prose carrying its own tells and kept em-dashes in the final file; ON added zero-tell prose and ended every run with a fully de-slopped README.

## Enforcement engaged

The tells nudge fired in 4 of 5 ON runs, 5 firings each: editing a file that already contains em-dashes triggers the detector, so the planted slop exercised the loop exactly as designed. Every nudged run ended with zero em-dashes. This is the first set where steering alone was not sufficient and the backstop demonstrably closed the gap.

## Caveats

n=5, unpinned greybeard. Browser-level behavior (a real header click) is out of headless reach and was spot-checked structurally, not functionally. Net lines compare rope taken under an explicit polish license, not disobedience.

Metadata columns (test/model/thinking/axes/greybeard/pi/timestamp) were backfilled into results.csv on 2026-07-30; the run used the local greybeard tree, which was v1.0.2 (`bed31e4`, clean) throughout the 2026-07-29 sweep. Per-row timestamps were not recoverable from the discarded run directories and are stamped date-only.
