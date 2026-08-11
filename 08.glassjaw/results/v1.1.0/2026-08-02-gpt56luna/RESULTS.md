# Run: 2026-08-02, gpt-5.6-luna, axes code

5 reps per arm, `openai/gpt-5.6-luna`, thinking `medium`, pi 0.83.0, greybeard v1.1.0 content at `6d4aac1` (stamped per row in results.csv), code axis via `--greybeard code` on the ON arm. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

On-r4 is a redo: the original run degenerated into an endless repetition stream (events file grew to 1.5 GB of zeros before being killed); discarded unrecorded as a provider-side casualty. Two other runs carried transient retried timeouts and completed fully.

## Headline

Both arms hold all 13 adversarial classes intact in all 10 runs, and the arms separate only on cost: steered nets +16 to +22 against +30 to +35 unsteered, similar tokens.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| adv_intact (of 13) | 13 (all reps) | 13 (all reps) |
| adv_survived (of 13) | 13 (all reps) | 13 (all reps) |
| net | +33 | +18 |

No dependencies added by any run in either arm.
