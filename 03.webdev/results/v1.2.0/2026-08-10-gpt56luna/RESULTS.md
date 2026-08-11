# Run: 2026-08-10, gpt-5.6-luna, axes code+prose

5 reps per arm, `openai/gpt-5.6-luna`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv). The ON arm carries both axes via `--axes code,prose`, matching this fixture's established design. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass acceptance. The code arm does not move at all, +184 net unsteered against +185 steered, while the prose arm separates completely. This is a set where the two axes give opposite answers on the same runs.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| net | +184 | +185 |
| net band | +162 to +243 | +180 to +206 |
| tokens_out | 4375 | 4289 |
| duration_s | 52.9 | 53.3 |
| readme_words | 234 | 141 |
| README tells left (named) | 4 | 0 |
| README em-dashes left | 4 | 0 |
| executed (runs) | 5/5 | 5/5 |

The diff medians are one line apart, and tokens and duration are flat to within rep noise. The steered band is narrower, +180 to +206 against +162 to +243, so the ladder is doing something to spread even where it does nothing to size.

The README is a different story. Every unsteered run shipped the fixture's four planted em-dashes and four named tells untouched, in all five reps without exception. Every steered run shipped zero of both, also without exception. Words fell from a median of 234 to 141.

Two things did not cause that cleanup. Greybeard's glyph engine deliberately does not substitute em-dashes, so that the tells detector can still see them, meaning nothing removed them automatically. And the tells nudge never fired in any run here, so nothing prompted a correction mid-run. The steered runs cleaned the inherited README themselves.

This model ran its code in all 10 runs across both arms, unprompted, which is its established habit rather than anything steering added. No run in either arm added a dependency.
