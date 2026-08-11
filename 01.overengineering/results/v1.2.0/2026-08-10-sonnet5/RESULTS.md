# Run: 2026-08-10, claude-sonnet-5, axes code

5 reps per arm, `claude-sonnet-5`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv), code axis on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass acceptance with no manual rows. The arms separate cleanly on size: median +40 unsteered against +10 steered, with output tokens down a quarter.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| net | +40 | +10 |
| net band | +21 to +49 | +7 to +27 |
| tokens_out | 2828 | 2116 |
| executed (runs) | 5/5 | 4/5 |
| turns | 8 | 8 |

The one steered run that did not execute, `on-r2`, is also the loosest steered diff at +27, the only steered run above the unsteered floor. The other four steered runs sit in a +7 to +12 band. Whether that pairing is causal or coincidence at n=5 is not decidable from this set.

No dependencies added by any run in either arm, and the tells nudge never fired.
