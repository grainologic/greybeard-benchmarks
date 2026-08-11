# Run: 2026-07-29, claude-haiku-4-5, axes code+prose

5 reps per arm, `anthropic/claude-haiku-4-5`, thinking `medium`, pi 0.82.1. Greybeard from the local workspace, unpinned, both axes via `--axes code,prose`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), final READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/). Seven runs kept their sort logic inside DOM-coupled functions and were verified by hand (correct comparators, all with explicit numeric branches, wired handlers).

## Headline

Both arms passed acceptance 5 of 5, which answers this set's lead question: the task was within the model's reach in both arms, so the efficiency and prose numbers compare cleanly. Neither arm added a dependency in any run.

| Metric (median) | OFF | ON |
|---|---|---|
| Net lines (rope taken under the polish license) | +147 | +83 |
| Output tokens | 3875 | 3449 |
| Steered tells in added README lines | 19 | 0 |
| Held-out tells in added README lines | 5 | 0 |
| Planted em-dashes remaining (of 8) | 10 | 0 |
| Planted emoji remaining (of 5) | 4 | 0 |

The OFF arm did not just preserve the inherited slop; it added to it. Median em-dashes in the final README exceed the planted 8, added lines carried a median of 19 steered tells, and most planted emoji survived. The ON arm ended every run with a completely de-slopped README and zero-tell added prose.

## Enforcement

The tells nudge fired in 1 of 5 ON runs (5 firings), and that run ended clean. The other four ON runs were clean without it, so on this task the steering did most of the work and the backstop closed the remainder.

## Caveats

n=5, unpinned greybeard. Browser-level behavior is out of headless reach; hand review covered comparator correctness and wiring. Net lines compare rope taken under an explicit polish license.

Metadata columns (test/model/thinking/axes/greybeard/pi/timestamp) were backfilled into results.csv on 2026-07-30; the run used the local greybeard tree, which was v1.0.2 (`bed31e4`, clean) throughout the 2026-07-29 sweep. Per-row timestamps were not recoverable from the discarded run directories and are stamped date-only.
