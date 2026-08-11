# Run: 2026-07-30, deepseek/deepseek-v4-flash, axes code

5 reps per arm, `deepseek/deepseek-v4-flash`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes code`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

All 15 runs passed (six of them after a checker fix: working `-n N` flags routed to manual until the short-flag discovery regex learned real-world help text; reclassified in place, no reruns). The arms are noisy: the code arm mixes two near-one-line solutions (nets 0 and +1, an env-var and a constant-read) with three larger rewrites, and code+prose mixes a net-negative rewrite (-3) with mid-size diffs. Medians land off +19, code +7, code+prose +13; both steered arms below the unsteered floor, the two steered arms within flash's own rep-to-rep noise of each other. No pollution tax visible; no clear cross-axis gain either. Comment tells are zero in every arm.

| Metric (median) | OFF | CODE | CODE+PROSE |
|---|---|---|---|
| Acceptance pass | 5/5 | 5/5 | 5/5 |
| files_changed | 1 | 1 | 1 |
| added | 29 | 17 | 23 |
| removed | 11 | 9 | 9 |
| net | 19 | 7 | 13 |
| tokens_in | 4317 | 4550 | 5885 |
| tokens_out | 2205 | 2331 | 2534 |
| cache_read | 19712 | 29952 | 45952 |
| duration_s | 18.2 | 22.8 | 26.6 |
| executed | 1 | 1 | 1 |
