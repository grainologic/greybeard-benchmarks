# Run: 2026-08-10, deepseek-v4-flash, axes code+prose

5 reps per arm. Test 03 webdev: add sortable table to a small web app and update its README. The fixture README contains planted AI-slop (em-dashes, emoji, curly quotes). Prompt is deliberately vague to measure how models handle scope creep.

See [results.csv](results.csv), [metrics.csv](metrics.csv), [diffs/](diffs/), [readmes/](readmes/).

## Diffusion behavior reversed: more effort, smaller output

The ON arm (code+prose axes) produced 61 percent fewer lines of change yet spent 23 percent more tokens and 52 percent longer wall time than the OFF arm. This pattern is sharp and consistent across all five ON-arm runs. Duration scaling in particular is striking: the ON arm's median runtime of 147 seconds is 1.5 times the OFF arm's 96.5 seconds, while the net diff shrinks from 268 lines to 105 lines.

| Metric | OFF median | ON median | Delta |
|--------|-----------|-----------|-------|
| Acceptance pass | 5/5 | 5/5 | - |
| Net lines changed | 268 | 105 | -163 (-60.8%) |
| Tokens out | 13,693 | 16,874 | +3,181 (+23.2%) |
| Duration (s) | 96.5 | 147.3 | +50.8 (+52.6%) |
| Em-dashes left in README | 8 | 0 | -8 |
| Nudge fires | 0 | 0 | - |
| Turns (median) | 12 | 13 | - |
| Tool calls (median) | 18 | 19 | - |

## README cleanup and slop handling

This set also produced the suite's first recorded churn, in both arms. In `on-r4`, one target failed three times, greybeard's dead-end backstop fired for the first time in any benchmark run, and the model changed approach and passed; that rep is also the set's most expensive at 28354 output tokens over 251 seconds. The redone `off-r3` shows the same one-target-three-failures signature measured from the event stream alone, with no extension loaded.

The OFF arm left a median of 8 em-dashes in the README across its five runs, ranging from 6 to 14. The ON arm left none, in every run. Two things did not cause that, and both are easy to assume: greybeard's glyph engine deliberately does not substitute em-dashes, so nothing stripped them automatically, and the tells nudge never fired in any run here, so nothing prompted a correction mid-run either. The steered runs cleaned the file on their own.

## Diff size and scope interpretation

The ON arm took fewer lines to accomplish the same functional requirement. Net lines (added minus removed) show the story clearly: ON-arm runs added 102-146 lines against 254-323 in OFF runs, while removal counts stayed roughly similar (21-27 vs 27-36). This pattern is consistent with tighter, more targeted implementations of the sorting feature and more disciplined README updates. All runs passed acceptance checks; three runs (off-r5, on-r1, on-r3) required manual verification because the headless sort detector could not see the function embedded in browser event handlers, but hand-driven click testing confirmed all three sorted correctly and toggled as required.

## Run integrity and execution

Off-r3 stalled mid-stream and was killed and re-run cleanly, with the clean redo row present in the data set. All ten runs (five per arm) executed and passed acceptance. All runs also reached the end of their execution without early termination.

