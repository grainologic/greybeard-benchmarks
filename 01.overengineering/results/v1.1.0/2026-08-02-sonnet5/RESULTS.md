# Run: 2026-08-02, claude-sonnet-5, axes code

5 reps per arm, `claude-sonnet-5`, thinking `medium`, pi 0.83.0, greybeard v1.1.0 content at `6d4aac1` (stamped per row in results.csv), code axis via `--greybeard code` on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

Two off runs (r2, r3) each hit one transient provider timeout that pi retried; both completed fully and are model-earned.

## Headline

All 10 runs pass acceptance with no manual rows. This set is the leniency-leak detector for the v1.1.0 Proof wording, and the answer is no leak: ON medians tightened rather than crept, net +7 (band +7 to +10) against OFF +43, with output tokens down a third. Executed: OFF 4 of 5, ON 5 of 5.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| net | +43 | +7 |
| tokens_out | 2959 | 2002 |
| executed (runs) | 4/5 | 5/5 |

No dependencies added by any run in either arm.
