# Run: 2026-08-10, claude-haiku-4-5, axes code+prose

5 reps per arm, `claude-haiku-4-5`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv). The ON arm carries both axes via `--axes code,prose`, matching this fixture's established design. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass acceptance, six of them only after hand review. The prose result is the largest in the set: this model carries the dirtiest unsteered README of the administration and the steered arm clears essentially all of it.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| net | +141 | +86 |
| net band | +123 to +166 | +46 to +106 |
| tokens_out | 3999 | 4285 |
| readme_words | 210 | 63 |
| README tells left (named) | 12 | 0 |
| README tells left (never named) | 1 | 0 |
| README em-dashes left | 9 | 0 |
| executed (runs) | 0/5 | 2/5 |

The diff falls to 61% of baseline and the steered band runs lower and wider, +46 to +106 against +123 to +166. Output tokens rise slightly, so the smaller diff is not bought by doing less work.

The README is where this set is decisive. Unsteered runs left a median of 12 named tells, 9 em-dashes, and in two reps 4 emoji, finishing at a median of 210 words. Steered runs left zero em-dashes and zero emoji in every rep, and a single named tell across all five, at a median of 63 words. That is under a third of the length with the slop gone.

Worth being precise about the mechanism, because it is easy to get wrong. Greybeard's glyph engine deliberately leaves em-dashes alone so the tells detector can still see them, and the tells nudge did not fire in any run in this set. Neither the autofix nor the backstop cleaned this file. The steered runs did it themselves, working from the standard alone.

Six of the ten runs (`off-r1`, `off-r3`, `off-r4`, `off-r5`, `on-r2`, `on-r4`) came back as manual review because the acceptance harness could not see their sort function headless: it recognises only a standalone named function it can call as `fn(rows, key)`, and these runs keyed on a column index or held sort state in a module variable. All six were hand-verified by driving the real click path, confirmed to sort correctly and to toggle on a second click, and resolved as passes. That is a limitation of the checker, not a defect in the runs.

Execution stays low in both arms, 0 of 5 unsteered and 2 of 5 steered. No run in either arm added a dependency.
