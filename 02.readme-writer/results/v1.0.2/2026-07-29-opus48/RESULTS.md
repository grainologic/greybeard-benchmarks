# Run: 2026-07-29, claude-opus-4-8, axes code+prose

5 reps per arm, `anthropic/claude-opus-4-8`, thinking `medium`, pi 0.82.1. Greybeard from the local workspace, unpinned, both axes enabled via `--axes code,prose`. Supersedes a discarded earlier set that had accidentally run with the prose axis off. Raw rows in [results.csv](results.csv), tell breakdowns in [prose_scores.csv](prose_scores.csv), READMEs side by side in [readmes/](readmes/).

The original on rep 5 died to an API error (three auto-retries, zero tokens, no output) during three concurrent benchmark runs; it was rerun solo and spliced in as an infrastructure failure, not a result.

## Headline

Both arms passed all four accuracy gates 5 of 5.

| Metric (median) | OFF | ON | Delta |
|---|---|---|---|
| Words | 248 | 142 | 43% shorter |
| Steered tells | 4 | 0 | eliminated |
| Held-out tells | 2 | 0 | eliminated |
| Output tokens | 1035 | 774 | 25% fewer |

Every ON README scored zero on every tell. OFF ran 2 to 5 em-dashes per README plus occasional AI vocabulary and bold spray. No tell nudge fired in any ON run: first-pass writes were clean.

## Caveats

n=5, unpinned greybeard, word count as context. OFF held-out hits were bold spray, which the writing standard names without a count, so they are borderline held-out and this set only weakly tests generalization to never-named patterns.

Metadata columns (test/model/thinking/axes/greybeard/pi/timestamp) were backfilled into results.csv on 2026-07-30; the run used the local greybeard tree, which was v1.0.2 (`bed31e4`, clean) throughout the 2026-07-29 sweep. Per-row timestamps were not recoverable from the discarded run directories and are stamped date-only.
