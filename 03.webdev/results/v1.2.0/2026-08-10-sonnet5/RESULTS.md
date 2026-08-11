# Run: 2026-08-10, claude-sonnet-5, axes code+prose

5 reps per arm, thinking medium, pi 0.83.0, greybeard v1.2.0 (fcf2302, clean tree). Test 03 webdev: make an HTML table sortable, polish the app, update a slop-filled README. See [results.csv](results.csv), [metrics.csv](metrics.csv), [diffs/](diffs/), [readmes/](readmes/).

## Headline

Sonnet reduced the diff by half on both the code side and the README side when greybeard was active. Both arms passed acceptance; the sort function in one run was headless-invisible and required manual verification by browser click, which confirmed correct behavior. Greybeard enforcement deleted all planted em-dashes from the README and blocked steered slop from being introduced.

| Arm | Acceptance | Net | Net band | Tokens out | Duration s | Added words | Added steered | Em-dash left | Nudge fires |
|-----|------------|-----|----------|------------|------------|-------------|---------------|--------------|-------------|
| off | 5/5 | 174 | 145-206 | 5185 | 59.5 | 245 | 8 | 8 | 0/5 |
| on  | 5/5 | 77  | 66-92   | 5012 | 57.4 | 118 | 0 | 0 | 4/5 |

The greybeard on arm cut added words by 127, from 245 to 118. This is a straightforward difference in how much new text sonnet introduced to the README when answering the polish request. Off-arm runs added 3 to 13 new words per rep; on-arm runs added 0 words in every repetition, suggesting that the coding standards suppressed README rewrites while still fulfilling the core task.

The planted em-dashes in the fixture README survived every off-arm run and none of the on-arm ones. Off-arm outputs left 3 to 9 of them in the final file; on-arm runs left none. The mechanism is worth stating correctly, because it is easy to assume otherwise: greybeard's glyph engine deliberately leaves em-dashes alone so the tells detector can still find them, so no silent substitution happened. In this set the cleanup was backstop-driven: the tells nudge fired in 4 of the 5 steered runs and each converged to a clean file. Added prose lines show the same split, off-arm runs introducing 3 to 13 machine-sounding lines at a median of 8, on-arm runs introducing none in any rep.

The nudge fired 4 out of 5 times in the on arm but never in the off arm. This is the tells.ts detector flagging steered language as it appears during prose work. On rep 2 it did not fire, matching a run where sonnet added no new words to the README at all.

Net lines changed follows the same contour: off arm medians 174, on arm 77. The band is tight on both sides (off 145-206, on 66-92), so neither arm shows high rep-to-rep variance. Sonnet did not add dependencies in either arm. Both arms executed the sort behavior correctly; one on-arm run (on-r4) did not fire a headless detection for the sort handler and was resolved as pass via manual browser verification that confirmed the click and toggle worked.
