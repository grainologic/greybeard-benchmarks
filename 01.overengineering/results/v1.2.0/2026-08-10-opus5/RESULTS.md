# Run: 2026-08-10, claude-opus-5, axes code

5 reps per arm, `claude-opus-5`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv), code axis on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass acceptance with no manual rows. This is the widest arm separation in the set family and the tightest steered convergence: the five steered runs land at +11, +11, +12, +11, +13, a two-line band, against an unsteered spread of +52 to +84.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| net | +54 | +11 |
| net band | +52 to +84 | +11 to +13 |
| tokens_out | 4519 | 1979 |
| executed (runs) | 5/5 | 4/5 |
| turns | 10 | 7 |

Output tokens fall by more than half, and the unsteered arm is the most expensive in the sweep at its top end, `off-r2` spending 7238 tokens over 15 turns to ship +54.

Turns drop from 10 to 7 and tool calls from 11 to 7, so the steered arm reaches a smaller answer in fewer moves rather than deliberating longer to get there.

No dependencies added by any run in either arm, and the tells nudge never fired.
