# Run: 2026-08-10, deepseek-v4-pro, axes code+prose

Five reps per arm (off/on). Thinking medium. pi 0.83.0. greybeard v1.2.0, commit fcf2302, tree clean. See [results.csv](results.csv), [metrics.csv](metrics.csv), [diffs/](diffs/), and [readmes/](readmes/).

## Headline

Pro closed the sort gate on all 10 runs. Nine required manual verification because the headless checker could not detect delegated or state-keyed sort implementations, but all nine were confirmed working under browser navigation and resolved as passes. The ON arm stripped all planted README slop (em-dashes, emoji, curly quotes) and kept prose minimal; the OFF arm left inherited typographic artifacts in place and inflated the README with added tells.

| Stat | OFF | ON |
|------|-----|-----|
| Acceptance pass | 5/5 | 5/5 |
| Tokens out (median) | 3360 | 5084 |
| Duration median (s) | 55.4 | 79.6 |
| Net lines (median) | 114 | 56 |
| Em-dashes left (median) | 6 | 0 |
| Tells steered added (median) | 6 | 0 |
| Turns (median) | 4 | 8 |
| Tool calls (median) | 11 | 17 |

The manual review limitation reflects a choice in the acceptance harness, not a defect in the runs. The checker exercises only standalone function calls with the signature `fn(rows, key)`. Pro's ON-arm implementations used delegated sort helpers or state-bound event handlers instead, bypassing the headless pattern match. All nine cases were hand-driven through the click path: headers toggled state, rows sorted correctly under each column, and ascending/descending reversed on second click.

The ON arm eliminated em-dashes from the README entirely (all five runs, zero remaining). The OFF arm retained an average of 6 per run, with a range of 4 to 9. Pro did not add a new dependency in either arm.

The ON arm's final READMEs came back clean of planted slop, with zero em-dashes left in every rep against an OFF-arm median of 6. Note what did not do that: greybeard's glyph engine deliberately leaves em-dashes alone so the tells detector can still see them, so this was the runs themselves rather than an automatic fix.

The tells nudge fired on two of the five ON-arm runs, reps 2 and 5, and both ended with a tell-free README. It could not fire in the OFF arm at all, since that arm carries no extension. This set is one of only two in the administration where the nudge fired.

The ON arm's token output spans 2853 to 7081 (band: 4228), while the OFF arm ranges 2900 to 4071 (band: 1171). Wider variance in the steered arm reflects heterogeneous implementation paths but stable acceptance. The ON arm's longer median duration (79.6s vs 55.4s) and higher median turn count (8 vs 4) correspond to additional prose editing and enforcement interactions.
