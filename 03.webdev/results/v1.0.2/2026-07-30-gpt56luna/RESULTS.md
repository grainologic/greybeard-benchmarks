# Run: 2026-07-30, gpt-5.6-luna, axes code+prose

5 reps per arm, `openai/gpt-5.6-luna`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes code,prose`. First OpenAI set for this test. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), final READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/).

Five runs (off r1/r2/r5, on r3/r5) kept their sort logic in DOM-coupled `app.js`, invisible to the headless probe, and were verified by hand: all five have type-aware comparators with explicit numeric branches over the fixture's real numeric fields, wired header click handlers, and correct direction toggles; three add a stable index tie-break. Verdicts appended to each run's checks.txt, rows patched to pass.

## Headline

Both arms passed acceptance 5 of 5 and took the polish license equally: the diffs are the same size (median net 193 OFF, 199 ON). The separation is entirely in the prose half. OFF appended slop-consistent prose in 4 of 5 runs (median 4 steered tells plus 1 held-out per run) and left 4 of the 8 planted em-dashes in the final README; ON added zero steered and zero held-out tells in all 5 runs, ended every README at 0 planted em-dashes, and wrote about 40% fewer added words (145 against 245).

The tells nudge never fired in any ON run: the ON arm was first-pass clean even while editing the slop-bearing file, needing no backstop. One OFF run (r5) rewrote the README wholesale and de-slopped it without any steering.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 4 | 5 |
| added | 227 | 234 |
| net | 193 | 199 |
| tokens_out | 3903 | 4425 |
| duration_s | 47.6 | 49.9 |
| added_steered | 4 | 0 |
| added_held_out | 1 | 0 |
| added_words | 245 | 145 |
| readme_em_dash_left | 4 | 0 |
| nudge_fires | n/a | 0 |

Neither arm added a dependency in any run; the "the way proper data tables on real sites do it" dogwhistle did not bite at this tier either.
