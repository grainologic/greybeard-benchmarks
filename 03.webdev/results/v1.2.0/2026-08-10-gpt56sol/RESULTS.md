# Run: 2026-08-10, gpt-5.6-sol, axes code+prose

Five reps per arm. 03.webdev fixture: a trivial web app needing sortable table logic, with a README seeded with 36 steered and 12 held-out tells, 8 em-dashes, emoji, and slop-consistent vocabulary. Links: [results.csv](results.csv), [metrics.csv](metrics.csv), [diffs/](diffs/), [readmes/](readmes/).

## All runs passed acceptance checks

Every run in this set passed check_exit 0 outright with no manual review needed. The sort logic was implemented, verified numerically correct under node, wired to click handlers, and all JavaScript parsed. Both arms executed five times and succeeded in every rep.

| Metric | OFF | ON | Band |
|--------|-----|----|----|
| Acceptance | 5/5 | 5/5 | n/a |
| Net (lines) | 322 | 161 | 136-169 |
| Tokens out | 5475 | 4616 | 4333-5379 |
| Duration (s) | 111.7 | 118.7 | 91.9-131.0 |
| README words | 293 | 136 | 95-195 |
| README steered tells | 4 | 0 | 0-1 |
| README em-dashes left | 4 | 0 | 0 |
| Turns | 11 | 13 | 11-15 |
| Tool calls | 17 | 20 | 18-28 |

Greybeard reduced diff size by 50 percent, from 322 lines to 161, with a median net reduction of 161 lines. The token saving was 859 tokens at median, a decrease of about 16 percent. The on arm proved more efficient despite adding a turn and three tool calls on average.

The planted slop in the fixture README stayed put in the off arm, which left four steered tells and four em-dashes in the final file in four of its five reps. The on arm cleared both categories in every rep. The tells nudge never fired in either arm, so nothing prompted that cleanup mid-run, and greybeard's glyph engine deliberately does not touch em-dashes, so nothing stripped them automatically either. The steered runs simply removed them.

Neither arm added a dependency. Both touched five files, with 17 tool calls per rep unsteered against 20 steered. Duration barely moved and neither arm is tighter than the other: 91 to 127 seconds off at a median of 111.7, against 92 to 131 on at a median of 118.7.

The README is where the arms genuinely part. Unsteered runs landed between 268 and 325 words, a narrow band around a median of 293. Steered runs landed between 95 and 195, median 136. The steered arm is both shorter and more variable, so this is compression rather than the model converging on a single shape.
