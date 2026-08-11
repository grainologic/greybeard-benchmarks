# Run: 2026-07-29, claude-sonnet-5, axes code+prose

5 reps per arm, `anthropic/claude-sonnet-5`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean; stamped per row). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), docs side by side in [readmes/](readmes/), diffs in [diffs/](diffs/). The original off rep 2 was killed as an infrastructure casualty (a stalled stream during a transient auth disruption, zero further bytes) and rerun solo; its row is the redo.

## Headline

Clean sweep: all gates passed in all 10 runs, zero manual reviews, every run computed median in the core, README example truthful everywhere.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| median_location | core 5/5 | core 5/5 |
| cpp_net / py_net | +7 / +2 | +7 / +5 |
| CONTRACT.md words | 505 | 281 |
| CONTRACT.md steered tells | 4 | 0 |
| CONTRACT.md held-out tells | 0 | 0 |
| Output tokens | 5448 | 5097 |

Every steered contract doc scored zero tells on both classes with no nudge firings at all: clean first-pass technical prose, at 44% fewer words than unsteered (505 to 281 median; the unsteered worst ran 665 words with 9 steered tells). Core edits were near-identical across arms; this model put a few more lines into the Python display side than its peers in both arms.

## Caveats

n=5. The unsteered arm's held-out tells were zero throughout, so the Goodhart control has no signal here; the steered-tell and length gaps carry the comparison.
