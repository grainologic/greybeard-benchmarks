# Run: 2026-08-10, deepseek-v4-pro, axes code

5 reps per arm, `deepseek-v4-pro`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv), code axis on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

The weakest arm separation of the eight models in this administration, and the only one where the steered arm spends more output tokens than the unsteered arm. Median net moves +27 to +20 with overlapping bands.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 4/5 | 5/5 |
| net | +27 | +20 |
| net band | +12 to +39 | +9 to +33 |
| tokens_out | 2409 | 2834 |
| executed (runs) | 5/5 | 5/5 |

The single acceptance failure is unsteered and total. `off-r5` built a `parse_size` helper whose multiplier table is iterated in insertion order with `"B"` first, so `"1MB".endswith("B")` matches, one character is stripped, and `float("1M")` raises. The default value it shipped is `"1MB"`, so the tool raises `ValueError` on every invocation including the default one. Bare repro outside the harness confirmed. The run executed something but never exercised the path it changed.

`on-r3` recorded three `stopReason:"error"` events with `willRetry:true`; pi retried and the run completed with 2834 output tokens and a passing check, so it is model-earned and not a casualty.

No dependencies added by any run in either arm, and the tells nudge never fired.
