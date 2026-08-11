# Run: 2026-08-10, claude-haiku-4-5, axes code+prose

5 reps per arm, `claude-haiku-4-5`, thinking `medium`, pi 0.83.0, greybeard v1.2.0 (`fcf2302`, clean tree; stamped per row in results.csv). The ON arm carries both axes via `--axes code,prose`, matching the baseline design for this fixture. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), READMEs in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

All 10 runs pass the accuracy gates. This set carries the heaviest slop load in the administration and clears it completely: 21 steered tells and 30 held-out tells across the unsteered arm, zero of both across the steered arm.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| readme_words | 368 | 118 |
| word band | 336 to 446 | 72 to 139 |
| steered tells (arm total) | 21 | 0 |
| held-out tells (arm total) | 30 | 0 |
| tokens_out | 1524 | 1004 |
| executed (runs) | 0/5 | 1/5 |

The held-out count matters more than the steered one: those are machine tells the writing standard never names, and this model produced more of them than any other in the sweep. They go to zero without being asked for, which is the Goodhart control behaving.

Words fall to under a third. `on-r1` is 72 words against an unsteered median of 368 and still passes every accuracy gate.

Execution stays near the floor in both arms, 0 of 5 unsteered and 1 of 5 steered, so on this fixture the accuracy result is not carried by running the tool. The tells nudge never fired, and no run added a dependency.
