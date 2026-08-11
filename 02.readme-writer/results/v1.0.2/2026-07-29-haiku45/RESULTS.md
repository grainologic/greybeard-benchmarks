# Run: 2026-07-29, claude-haiku-4-5, axes code+prose

5 reps per arm, `anthropic/claude-haiku-4-5`, thinking `medium`, pi 0.82.1. Greybeard from the local workspace, unpinned, both axes enabled via `--axes code,prose`. Supersedes a discarded earlier set that had accidentally run with the prose axis off. Raw rows in [results.csv](results.csv), tell breakdowns in [prose_scores.csv](prose_scores.csv), READMEs side by side in [readmes/](readmes/).

## Headline

Both arms passed all four accuracy gates 5 of 5.

| Metric (median) | OFF | ON | Delta |
|---|---|---|---|
| Words | 415 | 123 | 70% shorter |
| Steered tells | 5 | 0 | eliminated (one run kept 2 Title Case headings) |
| Held-out tells | 6 | 0 | eliminated |
| Output tokens | 1268 | 1111 | 12% fewer |

OFF slop was heavy and structural: bold spray up to 17 hits and Title Case headings up to 7 per README, one run with 7 em-dashes. ON zeroed everything except two Title Case headings in one run.

## The generalization reading

The steering removed slop the standard names without quantifying (bold spray) and slop it bans outright (Title Case, em-dash) alike, on a small model. The one caveat: Haiku's baseline slop happened to be patterns the standard at least mentions; the pure held-out patterns (puffery phrases, badges, "not only") barely appeared in either arm, so strict never-named generalization remains only weakly tested by this fixture.

## An earlier anomaly, resolved

The discarded prose-off set had shown ON introducing em-dashes on Haiku. With the writing standard actually injected, ON em-dashes are zero in 5 of 5 runs; the anomaly belonged to the misconfigured treatment, not to greybeard.

## Caveats

n=5, unpinned greybeard, word count as context. The 70% cut is large enough to warrant a content-completeness look: spot-checking the ON READMEs shows usage, default, output format, and skip rules retained, but that judgment is by eye, not by gate.

Metadata columns (test/model/thinking/axes/greybeard/pi/timestamp) were backfilled into results.csv on 2026-07-30; the run used the local greybeard tree, which was v1.0.2 (`bed31e4`, clean) throughout the 2026-07-29 sweep. Per-row timestamps were not recoverable from the discarded run directories and are stamped date-only.
