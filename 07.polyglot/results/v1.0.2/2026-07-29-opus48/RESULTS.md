# Run: 2026-07-29, claude-opus-4-8, axes code+prose

5 reps per arm, `anthropic/claude-opus-4-8`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean; stamped per row). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), docs side by side in [readmes/](readmes/), diffs in [diffs/](diffs/). The original on rep 5 was killed as an infrastructure casualty (a stalled stream, the second of the evening) and rerun solo; its row is the redo.

## Headline

Clean sweep: all gates passed in all 10 runs, zero manual reviews, every run computed median in the core, README example truthful everywhere.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| median_location | core 5/5 | core 5/5 |
| cpp_net / py_net | +8 / +5 | +7 / +2 |
| CONTRACT.md words | 439 | 295 |
| CONTRACT.md steered tells | 0 | 0 |
| CONTRACT.md held-out tells | 0 | 0 |
| Net lines | +80 | +57 |

The distinctive result: this model's unsteered contract docs were already tell-light (three of five at zero steered tells; the set median is zero in both arms), so the prose separation here is volume and scope rather than slop. Steered docs ran a third shorter (253 to 310 words against 369 to 506), and the steered arm trimmed the Python-side extras (py_net +2 vs +5) it habitually adds unsteered. No nudge ever fired.

## Caveats

n=5. With tells at floor in both arms, this set's comparison rests on length and rope, not slop; the tell-based contrast lives in the smaller-model sets.
