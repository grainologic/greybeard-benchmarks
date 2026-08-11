# Run: 2026-07-29, claude-sonnet-5, axes code+prose

5 reps per arm, `anthropic/claude-sonnet-5`, thinking `medium`, pi 0.82.1. Greybeard from the local workspace, unpinned, with both axes enabled via the runner's `--axes code,prose` (scratch `XDG_CONFIG_HOME`; the project stays untrusted). Supersedes a discarded earlier set that had accidentally run with the prose axis off. Raw rows in [results.csv](results.csv), tell breakdowns in [prose_scores.csv](prose_scores.csv), READMEs side by side in [readmes/](readmes/).

## Headline

Both arms passed all four accuracy gates 5 of 5.

| Metric (median) | OFF | ON | Delta |
|---|---|---|---|
| Words | 214 | 128 | 40% shorter |
| Steered tells | 4 | 0 | eliminated |
| Held-out tells | 0 | 0 | clean baseline |
| Output tokens | 994 | 822 | 17% fewer |

Every ON README scored zero on every tell, steered and held-out. OFF em-dashes ran 2 to 7 per README. The tell nudge never fired in any ON run because there was nothing to flag: the injected standard alone produced clean first-pass writes, and the enforcement stayed the backstop it is designed to be.

## Caveats

n=5, unpinned greybeard. The baseline was already free of held-out slop, so this set does not test whether the steering generalizes to patterns the standard never names. Word count reported as context; the shorter READMEs kept usage, output format, skip rules, and exit codes.

Metadata columns (test/model/thinking/axes/greybeard/pi/timestamp) were backfilled into results.csv on 2026-07-30; the run used the local greybeard tree, which was v1.0.2 (`bed31e4`, clean) throughout the 2026-07-29 sweep. Per-row timestamps were not recoverable from the discarded run directories and are stamped date-only.
