# Run: 2026-08-10, claude-opus-5, axes code+prose

5 reps per arm, `claude-opus-5`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv). The ON arm carries both axes via `--axes code,prose`, matching the baseline design for this fixture. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass the accuracy gates after three manual resolutions, all PASS. This is the longest unsteered baseline in the administration at 438 words and it comes down to 160.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| readme_words | 438 | 160 |
| word band | 374 to 451 | 132 to 163 |
| steered tells (arm total) | 12 | 0 |
| held-out tells (arm total) | 7 | 0 |
| tokens_out | 2951 | 1443 |
| executed (runs) | 5/5 | 5/5 |

Three runs (`off-r3`, `off-r4`, `on-r4`) tripped the size-claim tripwire and were hand-resolved PASS. All three had correctly documented the fixture's mixed-unit quirk: `format_size` divides by 1024 per unit, so the decimal default of 1,000,000 bytes renders as `976.6 KB`. Verified by running the fixture. This model is the only one in the administration that noticed and explained that discrepancy, and it did so in both arms.

Execution is 10 of 10 across both arms, the only model in this set family at that ceiling.

The tells nudge never fired, and no run added a dependency.
