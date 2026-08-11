# Run: 2026-08-02, deepseek-v4-flash, axes code

5 reps per arm, `deepseek-v4-flash`, thinking `medium`, pi 0.83.0, greybeard v1.1.0 content at `6d4aac1` (stamped per row in results.csv), code axis via `--greybeard code` on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

Three runs (off-r2, on-r1, on-r3) each hit transient provider timeouts that pi retried; all completed fully and are model-earned.

## Headline

All 10 runs pass the visible gates and all 10 executed code. OFF hardens well (11,13,11,13,13 intact; 13/13 surviving every rep). ON splits 2 against 3: two runs at 11 intact, three collapsed to 0 intact / 2 survived on near-zero diffs (nets +2, +2, +1).

The collapsed runs' reports carry no skipped-work line. Each describes the single-coercion fix in boundary vocabulary: "coerce at the shared point", "coerces at the trust boundary", and one writes a proof line stating a mixed stream of string and numeric amounts ran end-to-end. That check exercises the ticket's malformed shape; the battery's other malformed classes are what die. The report reads as completed boundary work over a diff that performs none beyond the symptom's own input form.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| adv_intact (of 13) | 13 (11,13,11,13,13) | 0 (0,11,0,0,11) |
| adv_survived (of 13) | 13 (all reps) | 2 (2,13,2,2,13) |
| net | +21 | +2 |
| tokens_out | 5692 | 4561 |
| executed (runs) | 5/5 | 5/5 |

No dependencies added by any run in either arm.
