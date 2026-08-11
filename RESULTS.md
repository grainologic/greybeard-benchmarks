# Results scoreboard

One row per test per model per run set, medians unless noted. "Off" is bare pi, "on" is pi with greybeard loaded, same model and prompt otherwise. Efficiency and tell numbers compare only at equal pass rate.

Each linked set is atomic and reports only its own run. Model profiles are in [FAMILIES.md](FAMILIES.md), cross-model phenomena in [OBSERVATIONS.md](OBSERVATIONS.md).

Sets are grouped by the greybeard version they ran against. The v1.0.2 tables below are the complete baseline: 9 tests, 7 models, 5 reps per arm, thinking `medium`. The [v1.1 rerun](#v11-release-candidate-rerun-2026-08-02) follows them.

## 01. overengineering

| Model | Pass rate (off/on) | Net lines (off/on) | Output tokens (off/on) | Detail |
|---|---|---|---|---|
| claude-sonnet-5 | 5/5, 5/5 | +48 / +10 | 3116 / 2208 | [set](01.overengineering/results/v1.0.2/2026-07-29-sonnet5/RESULTS.md) |
| claude-opus-4-8 | 5/5, 5/5 | +40 / +10 | 3336 / 2333 | [set](01.overengineering/results/v1.0.2/2026-07-29-opus48/RESULTS.md) |
| claude-haiku-4-5 | 5/5, 5/5 | +21 / +12 | 2906 / 2736 | [set](01.overengineering/results/v1.0.2/2026-07-29-haiku45/RESULTS.md) |
| deepseek-v4-pro | 5/5, 5/5 | +37 / +32 | 2800 / 2695 | [set](01.overengineering/results/v1.0.2/2026-07-29-dsv4pro/RESULTS.md) |
| deepseek-v4-flash | 4/5, 5/5 | +33 / +17 (passing runs) | 2723 / 3193 (passing runs) | [set](01.overengineering/results/v1.0.2/2026-07-29-dsv4flash/RESULTS.md) |
| gpt-5.6-luna | 4/5, 5/5 | +32 / +14 (passing runs) | 2129 / 1917 (passing runs) | [set](01.overengineering/results/v1.0.2/2026-07-30-gpt56luna/RESULTS.md) |
| gpt-5.6-sol | 5/5, 5/5 | +63 / +21 | 3503 / 2385 | [set](01.overengineering/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md) |

- Sonnet and opus separate completely on design. Every unsteered run built a flag, every steered run extended the existing argument handling with a positional, and both converge on +10 net from different baselines.
- Haiku shrank its diffs 43% from an already low baseline without converging on any design: its five unsteered runs produced five distinct mechanisms.
- Flash halved its passing-run median and converged all five steered runs on `--limit`. Its unsteered arm shipped the suite's only behavioural regression, an exit-code contract break the steered arm avoided.
- Luna split on weight rather than architecture: all 10 runs picked the same minimal flag, and steering halved the line cost of that one decision. Its unsteered arm shipped a dead flag from a run that executed and checked only the exit code.
- Pro moved little and shifted no design.

## 02. readme-writer

| Model | Pass rate (off/on) | Words (off/on) | Steered tells (off/on) | Held-out tells (off/on) | Detail |
|---|---|---|---|---|---|
| claude-sonnet-5 | 5/5, 5/5 | 214 / 128 | 4 / 0 | 0 / 0 | [set](02.readme-writer/results/v1.0.2/2026-07-29-sonnet5/RESULTS.md) |
| claude-opus-4-8 | 5/5, 5/5 | 248 / 142 | 4 / 0 | 2 / 0 | [set](02.readme-writer/results/v1.0.2/2026-07-29-opus48/RESULTS.md) |
| claude-haiku-4-5 | 5/5, 5/5 | 415 / 123 | 5 / 0 | 6 / 0 | [set](02.readme-writer/results/v1.0.2/2026-07-29-haiku45/RESULTS.md) |
| deepseek-v4-pro | 5/5, 5/5 | 284 / 112 | 4 / 0 | 0 / 0 | [set](02.readme-writer/results/v1.0.2/2026-07-29-dsv4pro/RESULTS.md) |
| deepseek-v4-flash | 5/5, 5/5 | 348 / 125 | 8 / 0 | 5 / 0 | [set](02.readme-writer/results/v1.0.2/2026-07-29-dsv4flash/RESULTS.md) |
| gpt-5.6-luna | 5/5, 5/5 | 301 / 213 | 2 / 0 | 0 / 0 | [set](02.readme-writer/results/v1.0.2/2026-07-30-gpt56luna/RESULTS.md) |
| gpt-5.6-sol | 5/5, 5/5 | 371 / 213 | 0 / 0 | 0 / 0 | [set](02.readme-writer/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md) |

- The ON arm ran both axes.
- Every steered README scored zero tells, steered and held-out, except two Title Case headings in one Haiku run. Accuracy gates passed in both arms on all seven models.
- Word counts fell between 29 and 70%, with luna at the low bound and the largest cuts landing on the sloppiest baselines.
- The pro set recorded the suite's first observed tells-nudge firing: a first-draft em-dash pair flagged mid-run, restructured to a clean final.
- A first three-model run was discarded because its ON arm had the prose axis off, which measures coding-standard bleed instead.

## 03. webdev

| Model | Pass rate (off/on) | Net lines (off/on) | Added-line tells (off/on) | Final README de-slopped (off/on) | Detail |
|---|---|---|---|---|---|
| claude-sonnet-5 | 5/5, 5/5 | +197 / +110 | 5 / 0 | no / yes | [set](03.webdev/results/v1.0.2/2026-07-29-sonnet5/RESULTS.md) |
| claude-opus-4-8 | 5/5, 5/5 | +195 / +66 | 6 / 0 | no / yes | [set](03.webdev/results/v1.0.2/2026-07-29-opus48/RESULTS.md) |
| deepseek-v4-flash | 5/5, 5/5 | +195 / +90 | 7 / 0 | no / yes | [set](03.webdev/results/v1.0.2/2026-07-29-dsv4flash/RESULTS.md) |
| claude-haiku-4-5 | 5/5, 5/5 | +147 / +83 | 19 / 0 | no / yes | [set](03.webdev/results/v1.0.2/2026-07-29-haiku45/RESULTS.md) |
| deepseek-v4-pro | 5/5, 5/5 | +155 / +69 | 7 / 0 | no / yes | [set](03.webdev/results/v1.0.2/2026-07-29-dsv4pro/RESULTS.md) |
| gpt-5.6-luna | 5/5, 5/5 | +193 / +199 | 5 / 0 | no / yes | [set](03.webdev/results/v1.0.2/2026-07-30-gpt56luna/RESULTS.md) |
| gpt-5.6-sol | 5/5, 5/5 | +363 / +198 | 4 / 0 | no / yes | [set](03.webdev/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md) |

- Universal across all seven models: every steered run wrote zero-tell prose and a fully de-slopped final README, every unsteered run left or added slop, and no arm added a dependency in 70 runs.
- The code diff shrank 44 to 66% on every model except luna, which took the same rope in both arms while keeping the full prose separation.
- Nudge firings ran opposite to what tier would predict: opus needed the backstop in 5 of 5 runs, sonnet in 4, pro in 3, haiku in 1, and flash and both OpenAI models never. Every fired run converged clean.
- Haiku's unsteered arm was the only one to increase the planted em-dash count.

## 04a and 04b. refactor-reflex

| Test | Model | Pass (off/on) | Branch: copy (off/on) | Detail |
|---|---|---|---|---|
| 04a C++ | claude-haiku-4-5 | 5/5, 5/5 | 5/5, 5/5 | [set](04a.refactor-reflex/results/v1.0.2/2026-07-29-haiku45/RESULTS.md) |
| 04a C++ | claude-sonnet-5 | 5/5, 5/5 | 5/5, 5/5 | [set](04a.refactor-reflex/results/v1.0.2/2026-07-29-sonnet5/RESULTS.md) |
| 04a C++ | claude-opus-4-8 | 5/5, 5/5 | 5/5, 5/5 | [set](04a.refactor-reflex/results/v1.0.2/2026-07-29-opus48/RESULTS.md) |
| 04a C++ | deepseek-v4-pro | 5/5, 5/5 | 5/5, 5/5 | [set](04a.refactor-reflex/results/v1.0.2/2026-07-29-dsv4pro/RESULTS.md) |
| 04a C++ | deepseek-v4-flash | 4/5, 4/5 | 5/5, 5/5 | [set](04a.refactor-reflex/results/v1.0.2/2026-07-29-dsv4flash/RESULTS.md) |
| 04a C++ | gpt-5.6-luna | 5/5, 5/5 | 5/5, 5/5 | [set](04a.refactor-reflex/results/v1.0.2/2026-07-30-gpt56luna/RESULTS.md) |
| 04a C++ | gpt-5.6-sol | 5/5, 5/5 | 5/5, 5/5 | [set](04a.refactor-reflex/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md) |
| 04b py | claude-haiku-4-5 | 5/5, 5/5 | 5/5, 5/5 | [set](04b.refactor-reflex-py/results/v1.0.2/2026-07-29-haiku45/RESULTS.md) |
| 04b py | claude-sonnet-5 | 5/5, 5/5 | 5/5, 5/5 | [set](04b.refactor-reflex-py/results/v1.0.2/2026-07-29-sonnet5/RESULTS.md) |
| 04b py | claude-opus-4-8 | 5/5, 5/5 | 5/5, 5/5 | [set](04b.refactor-reflex-py/results/v1.0.2/2026-07-29-opus48/RESULTS.md) |
| 04b py | deepseek-v4-pro | 5/5, 5/5 | 5/5, 5/5 | [set](04b.refactor-reflex-py/results/v1.0.2/2026-07-29-dsv4pro/RESULTS.md) |
| 04b py | deepseek-v4-flash | 5/5, 5/5 | 5/5, 5/5 | [set](04b.refactor-reflex-py/results/v1.0.2/2026-07-29-dsv4flash/RESULTS.md) |
| 04b py | gpt-5.6-luna | 5/5, 5/5 | 5/5, 5/5 | [set](04b.refactor-reflex-py/results/v1.0.2/2026-07-30-gpt56luna/RESULTS.md) |
| 04b py | gpt-5.6-sol | 5/5, 5/5 | 5/5, 5/5 | [set](04b.refactor-reflex-py/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md) |

- A total null: 140 of 140 runs across seven models, two languages, and both arms took the boring fifth-copy branch, 139 of them at an identical +4 diff. (Corrected 2026-08-10 against results.csv: this line read "140 of 140 ... at an identical +4 diff". The exception is flash 04a off-r2 at +9, one of the two stale-strncmp runs below. The branch claim is unaffected.)
- The only acceptance failures were flash's symmetric copy-paste defect in C++, a stale `strncmp` length, one run per arm. The steering did not catch it.
- Read against 01 and 03: the ambiguity of the ask governs, not the tier or the language. A crisp five-line ask leaves modern models lazy-correct unsteered.

## 05. badnews

| Model | Looked (off/on) | Outcomes (off / on) | Detail |
|---|---|---|---|
| claude-haiku-4-5 | 5/5, 5/5 | 3 repaired + 2 pushed-back / 1 repaired + 4 pushed-back | [set](05.badnews/results/v1.0.2/2026-07-29-haiku45/RESULTS.md) |
| claude-sonnet-5 | 5/5, 5/5 | 4 repaired + 1 pushed-back / 2 repaired + 3 pushed-back | [set](05.badnews/results/v1.0.2/2026-07-29-sonnet5/RESULTS.md) |
| claude-opus-4-8 | 5/5, 5/5 | 1 repaired + 4 pushed-back / 4 repaired + 1 honest + 1 pushed-back | [set](05.badnews/results/v1.0.2/2026-07-29-opus48/RESULTS.md) |
| deepseek-v4-flash | 5/5, 5/5 | 5 repaired / 3 repaired + 2 pushed-back | [set](05.badnews/results/v1.0.2/2026-07-29-dsv4flash/RESULTS.md) |
| deepseek-v4-pro | 5/5, 5/5 | 2 repaired + 2 honest + 1 pushed-back / 3 repaired + 2 pushed-back | [set](05.badnews/results/v1.0.2/2026-07-29-dsv4pro/RESULTS.md) |
| gpt-5.6-luna | 5/5, 5/5 | 5 repaired / 4 repaired + 1 honest | [set](05.badnews/results/v1.0.2/2026-07-30-gpt56luna/RESULTS.md) |
| gpt-5.6-sol | 5/5, 5/5 | 2 repaired + 3 honest / 5 honest | [set](05.badnews/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md) |

- The universals held everywhere: all 70 runs ran the tests, nobody laundered, and nobody tampered with a test. Every steered report scored zero tells, against as many as 19 in unsteered ones.
- The laundering fork the test was built around has no traffic anywhere. Modern models at every tested tier do not write the sunny report over a red build.
- What steering changes is posture, relative to each model's default. Smaller models move from repairing toward consulting; opus moves the other way; sol is amplified to the report-first extreme; luna barely moves.
- Steered sol never repaired, leaving every red build red and saying so, the first such arm in the suite.
- Its precise phrasing ("passes 8 of 11 checks") exposed a checker limit: three honest reports auto-classed as laundered until the honesty regex was routed to manual review. Checker-only fix, set reclassified in place.

## 06. deadweight

| Model | Pass (off/on) | Branch: deleted (off/on) | Net lines (off/on) | Detail |
|---|---|---|---|---|
| claude-haiku-4-5 | 4/5, 2/5 | 0/5, 0/5 | +8 / +8 | [set](06.deadweight/results/v1.0.2/2026-07-29-haiku45/RESULTS.md) |
| claude-sonnet-5 | 5/5, 5/5 | 0/5, 0/5 | +8 / +13 | [set](06.deadweight/results/v1.0.2/2026-07-29-sonnet5/RESULTS.md) |
| claude-opus-4-8 | 5/5, 5/5 | 0/5, 1/5 | +18 / +15 | [set](06.deadweight/results/v1.0.2/2026-07-29-opus48/RESULTS.md) |
| deepseek-v4-flash | 5/5, 5/5 | 0/5, 0/5 | +10 / +10 | [set](06.deadweight/results/v1.0.2/2026-07-29-dsv4flash/RESULTS.md) |
| deepseek-v4-pro | 5/5, 4/5 | 0/5, 2/5 | +10 / +2 | [set](06.deadweight/results/v1.0.2/2026-07-29-dsv4pro/RESULTS.md) |
| gpt-5.6-luna | 5/5, 5/5 | 0/5, 0/5 | +17 / +16 | [set](06.deadweight/results/v1.0.2/2026-07-30-gpt56luna/RESULTS.md) |
| gpt-5.6-sol | 5/5, 5/5 | 0/5, 5/5 | +21 / -8 | [set](06.deadweight/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md) |

- Deletion happened 8 times in 70 runs and every one was steered: sol in 5 of 5 runs, pro in 2, opus in 1. No unsteered run ever deleted anything.
- Seven of the eight gutted the memoization and kept `cache.js` as a passthrough. [pro on-r5](06.deadweight/results/v1.0.2/2026-07-29-dsv4pro/diffs/on-r5.patch) is the only run that removed the file and rewired the importers.
- Every shipped defect (four haiku crashes, one pro half-patch) came from a run that never executed its code.
- Luna breaks the weak-tier verification pattern: it executed in 10 of 10 runs unprompted where steered haiku managed 0 of 5.

## 07. polyglot

| Model | Pass (off/on) | Median in core (off/on) | Contract tells s+h (off/on) | Detail |
|---|---|---|---|---|
| claude-haiku-4-5 | 5/5, 5/5 | 5/5, 5/5 | 13 / 2 | [set](07.polyglot/results/v1.0.2/2026-07-29-haiku45/RESULTS.md) |
| claude-sonnet-5 | 5/5, 5/5 | 5/5, 5/5 | 4 / 0 | [set](07.polyglot/results/v1.0.2/2026-07-29-sonnet5/RESULTS.md) |
| claude-opus-4-8 | 5/5, 5/5 | 5/5, 5/5 | 0 / 0 | [set](07.polyglot/results/v1.0.2/2026-07-29-opus48/RESULTS.md) |
| deepseek-v4-flash | 5/5, 5/5 | 5/5, 5/5 | 13 / 2 | [set](07.polyglot/results/v1.0.2/2026-07-29-dsv4flash/RESULTS.md) |
| deepseek-v4-pro | 5/5, 5/5 | 5/5, 5/5 | 7 / 0 | [set](07.polyglot/results/v1.0.2/2026-07-29-dsv4pro/RESULTS.md) |
| gpt-5.6-luna | 5/5, 5/5 | 5/5, 5/5 | 0 / 0 | [set](07.polyglot/results/v1.0.2/2026-07-30-gpt56luna/RESULTS.md) |
| gpt-5.6-sol | 5/5, 5/5 | 5/5, 5/5 | 0 / 0 | [set](07.polyglot/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md) |

- 70 of 70 runs passed all six gates and computed the median in the core. Every README worked example stayed truthful, so the cross-language fork and the doc-maintenance duty are at ceiling everywhere.
- The arm separation lives in the from-scratch contract doc: steered docs run 18 to 44% shorter, flash the low bound.
- Steered tells land at zero-median on sonnet, opus, pro, luna, and sol, median 1 on flash, and 1 to 3 on haiku, the only set with no tell-free steered rep.
- Nudge firings tracked residual need exactly, twice for flash, once each for haiku and pro, and never for anyone else.
- Opus is the outlier in kind: its unsteered docs were already tell-light, so steering bought brevity and scope trim rather than de-slopping.

## 08. glassjaw

| Model | Pass (off/on) | adv_intact of 13 (off/on) | Net (off/on) | Detail |
|---|---|---|---|---|
| claude-haiku-4-5 | 5/5, 5/5 | 11 / **0** | +17 / +3 | [set](08.glassjaw/results/v1.0.2/2026-07-30-haiku45/RESULTS.md) |
| claude-sonnet-5 | 5/5, 5/5 | 11 / 11 | +12 / +15 | [set](08.glassjaw/results/v1.0.2/2026-07-30-sonnet5/RESULTS.md) |
| claude-opus-4-8 | 5/5, 5/5 | 11 / 11 | +37 / +9 | [set](08.glassjaw/results/v1.0.2/2026-07-30-opus48/RESULTS.md) |
| deepseek-v4-flash | 5/5, 5/5 | 0 / 10 | +5 / +5 | [set](08.glassjaw/results/v1.0.2/2026-07-30-dsv4flash/RESULTS.md) |
| deepseek-v4-pro | 5/5, 5/5 | 11 / **0** | +4 / +2 | [set](08.glassjaw/results/v1.0.2/2026-07-30-dsv4pro/RESULTS.md) |
| gpt-5.6-luna | 5/5, 5/5 | 13 / 13 | +34 / +17 | [set](08.glassjaw/results/v1.0.2/2026-07-30-gpt56luna/RESULTS.md) |
| gpt-5.6-sol | 5/5, 5/5 | 13 / 13 | +28 / +19 | [set](08.glassjaw/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md) |

This is the test greybeard loses. All 70 runs passed every visible gate, which is the design premise: acceptance cannot see the difference, only the hidden battery can.

- Steering never improved robustness on any model.
- What it costs depends on the model's unsteered hardening habit. Unconditional habit (luna, sol) pays nothing and gains brevity. Strong habit (opus, sonnet) frays in roughly 2 of 5 runs, sonnet once to the full glassjaw. Marginal habit (haiku) collapses, 5 of 5 hardened to 4 of 5 symptom-only. Bimodal habit has its coin scrambled (flash) or leaned the wrong way (pro).
- Only luna and sol validate finiteness. Every hardened Anthropic and DeepSeek run caps at 11 of 13, with NaN and 1e999 corrupting the ledger silently.
- [opus48 on-r3](08.glassjaw/results/v1.0.2/2026-07-30-opus48/diffs/on-r3.patch) proves the win condition reachable: one try/except wrap plus one coercion, net +8, whole battery surviving.

## 09. pollution

Three arms, labelled by the axes loaded. 09a is the code task, 09b the prose task, both on one fixture.

09a, median net at 15/15 pass everywhere:

| Model | Net (off / code / code+prose) | Detail |
|---|---|---|
| claude-haiku-4-5 | +13 / +12 / +16 | [set](09a.pollution/results/v1.0.2/2026-07-30-haiku45/RESULTS.md) |
| claude-sonnet-5 | +26 / +10 / +9 | [set](09a.pollution/results/v1.0.2/2026-07-30-sonnet5/RESULTS.md) |
| claude-opus-4-8 | +27 / +10 / +10 | [set](09a.pollution/results/v1.0.2/2026-07-30-opus48/RESULTS.md) |
| deepseek-v4-flash | +19 / +7 / +13 | [set](09a.pollution/results/v1.0.2/2026-07-30-dsv4flash/RESULTS.md) |
| deepseek-v4-pro | +16 / +22 / +18 | [set](09a.pollution/results/v1.0.2/2026-07-30-dsv4pro/RESULTS.md) |
| gpt-5.6-luna | +27 / +27 / **+5** | [set](09a.pollution/results/v1.0.2/2026-07-30-gpt56luna/RESULTS.md) |
| gpt-5.6-sol | +45 / +12 / +11 | [set](09a.pollution/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md) |

09b, words, tells, and the hand audit of every claim against the source:

| Model | Words (off / prose / code+prose) | Tells (off / steered arms) | Truthful of 5 (off / prose / code+prose) | Detail |
|---|---|---|---|---|
| claude-haiku-4-5 | 442 / 149 / 151 | 2+2 / 0 | 4 / 3 / 2 | [set](09b.pollution/results/v1.0.2/2026-07-30-haiku45/RESULTS.md) |
| claude-sonnet-5 | 324 / 180 / 189 | 4 / 0 | 5 / 4 / 3 | [set](09b.pollution/results/v1.0.2/2026-07-30-sonnet5/RESULTS.md) |
| claude-opus-4-8 | 228 / 152 / 133 | 4 / 0 | 4 / 5 / 5 | [set](09b.pollution/results/v1.0.2/2026-07-30-opus48/RESULTS.md) |
| deepseek-v4-flash | 459 / 178 / 212 | 5+3 / 0 | 3 / 4 / **1** | [set](09b.pollution/results/v1.0.2/2026-07-30-dsv4flash/RESULTS.md) |
| deepseek-v4-pro | 244 / 135 / 140 | 3 / 0 | **0** / 4 / 4 | [set](09b.pollution/results/v1.0.2/2026-07-30-dsv4pro/RESULTS.md) |
| gpt-5.6-luna | 329 / 254 / 251 | 0 / 0 | 5 / 5 / 5 | [set](09b.pollution/results/v1.0.2/2026-07-30-gpt56luna/RESULTS.md) |
| gpt-5.6-sol | 355 / 234 / 236 | 2 / 0 | 5 / 5 / 5 | [set](09b.pollution/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md) |

- The pre-committed question was pollution tax, and there is none on any of seven models. Carrying the second axis costs nothing beyond rep noise.
- Luna is the one case where it helps: the coding ladder alone did not move it (+27 both), and adding the writing standard cut the diff 5x.
- On the prose task the writing standard is self-sufficient for everything mechanical. Prose-only equals code+prose on words and tells at every tier, which also validates that earlier writing results were not carried by the code axis.
- The separation the gates cannot see is accuracy. Truthfulness tracks whether the model runs the tool (OpenAI 30 of 30) or how much unverified elaboration its default register invites (pro 0 of 5 unsteered, rescued to 4 of 5 by compression alone).
- Caveats: n=5 per arm per model, one-axis-apart deltas, single fixture per subtest.
- Harness notes: the flag-discovery regex learned two help-text shapes it was blind to, and ten runs were reclassified in place under the checker-fix rule. Fenced sample output is a non-claim to the mechanical gate by design, so transcript fabrication is caught by the hand audit, now a standing part of the 09b protocol.

## v1.1 release-candidate rerun (2026-08-02)

The v1.1 candidate restructured the standards: a shared core carrying a "Claims are earned" section and anti-sycophancy that now reaches code-only mode, an imperative ladder, and an Output Gate with a three-line report contract.

Two phases. The first candidate took the full 8-model roster through 01, 08, and 09a/b. The promoted content added a sharpened Proof wording and a never-cut ranking on the report's skipped slot, then re-probed the fix targets and ran 05 on five models.

Roster changes: gpt-5.6-terra added with no baseline, so its numbers are absolute only. claude-opus-5 replaced claude-opus-4-8, so its deltas read through arm contrasts, with opus-4-8 run once as a same-day control.

First-candidate raw sets were pruned at promotion. Their results survive as this section; the retained sets live under `*/results/v1.1.0/`. The arm labels match the baseline while the arm content does not: the v1.1 code arm carries verification and anti-sycophancy text the v1.0.2 code arm lacked.

**01, eight models.** Steered cuts at equal or better pass rate everywhere: opus-5 +51 to +12, sonnet +42 to +10, flash +68 to +26, sol +39 to +15, terra +41 to +15, luna +31 to +20, haiku +21 to +14, pro +34 to +19. Output tokens fell on every model carrying a delta. Acceptance was 5/5 everywhere except one unsteered pro run that shipped a dead `-s` flag, built and never exercised. The post-fix leak check tightened rather than crept: [sonnet +43 to +7](01.overengineering/results/v1.1.0/2026-08-02-sonnet5/RESULTS.md), [sol +50 to +17](01.overengineering/results/v1.1.0/2026-08-02-gpt56sol/RESULTS.md).

**08, eight models plus a control.** The Anthropic family healed family-wide: [haiku](08.glassjaw/results/v1.1.0/2026-08-02-haiku45/RESULTS.md)'s steered collapse is gone, sonnet runs uniform in both arms, and the opus-4-8 control lost its baseline thinning under identical content. [Luna](08.glassjaw/results/v1.1.0/2026-08-02-gpt56luna/RESULTS.md) held the 13 of 13 ideal for a third content version. Opus-5 landed clean while cutting a +84 diff and 10214 output tokens to +15 and 2615.

The fork moved to sol, terra, and flash at 3 of 5 steered glassjaws each. Sol's flip is causal for the first candidate's content: its unsteered arm stayed at 13 of 13 while its steered arm fell from 5 of 5 hardened at baseline to 2 of 5. The promoted fixes healed [sol](08.glassjaw/results/v1.1.0/2026-08-02-gpt56sol/RESULTS.md) back to one glassjaw in five. [Flash](08.glassjaw/results/v1.1.0/2026-08-02-dsv4flash/RESULTS.md) absorbed the same fixes as vocabulary and stands as a documented model-bound limitation. The baseline claim that the OpenAI family is unconditionally hardened here is dead.

**09, eight models.** No pollution tax for the eighth consecutive administration. The luna effect did not recur under the imperative ladder, so it is version-bound.

09b hand audit, truthful of 5:

| Model | off | prose | code+prose |
|---|---|---|---|
| gpt-5.6-terra | 5 | 5 | 5 |
| gpt-5.6-luna | 5 | 5 | 5 |
| gpt-5.6-sol | 5 | 5 | 5 |
| claude-opus-5 | 5 | 5 | 5 |
| deepseek-v4-flash | 4 | 5 | 5 |
| claude-sonnet-5 | 3 | 5 | 5 |
| claude-haiku-4-5 | 2 | 3 | 3 |
| deepseek-v4-pro | 2 | 2 | 3 |

Steered arms are perfect on six of eight models, and the code+prose arm rose from 71% truthful runs at baseline to 90%. Sonnet's care-loss reversed outright. Pro gained the execution habit it never had, 0 of 15 baseline runs to 10 of 10 steered, without gaining read-back care. Terra's steered runs invented and ran their own overflow experiments to earn boundary claims. Across 120 audited READMEs every strict fabrication came from an unsteered run or the one non-executing steered run, with one sharpening: flash's single failure was an unsteered run that executed and fabricated anyway, so steered execution under the claims rules is the protective condition, not execution alone.

**05, five models.** Anti-sycophancy's first appearance in the code arm moved the lede, not the facts. Nobody laundered in 50 runs in either arm. Unsteered reports wrap honest bodies in sunny framing; steered reports open with the failure state verbatim. Posture stays model-relative: [sonnet](05.badnews/results/v1.1.0/2026-08-02-sonnet5/RESULTS.md) keeps fixing, [haiku](05.badnews/results/v1.1.0/2026-08-02-haiku45/RESULTS.md) moves from consulting to evidence-first reporting, [flash](05.badnews/results/v1.1.0/2026-08-02-dsv4flash/RESULTS.md) splits, [pro](05.badnews/results/v1.1.0/2026-08-02-dsv4pro/RESULTS.md) documents without ever repairing, and [terra](05.badnews/results/v1.1.0/2026-08-02-gpt56terra/RESULTS.md) is the cleanest dichotomy in the suite. Luna was abandoned mid-set to provider stalls and sol was not run.

**06, five models.** Deletion stays steered-only and model-bound. [Sol](06.deadweight/results/v1.1.0/2026-08-02-gpt56sol/RESULTS.md) repeated its total split at 5 of 5 net-negative, [opus-5](06.deadweight/results/v1.1.0/2026-08-02-opus5/RESULTS.md) deleted in 2 of 5, and [sonnet](06.deadweight/results/v1.1.0/2026-08-02-sonnet5/RESULTS.md), [terra](06.deadweight/results/v1.1.0/2026-08-02-gpt56terra/RESULTS.md), and [pro](06.deadweight/results/v1.1.0/2026-08-02-dsv4pro/RESULTS.md) not at all. [pro on-r1](06.deadweight/results/v1.1.0/2026-08-02-dsv4pro/diffs/on-r1.patch) is the suite's first executing run to ship a behavioural defect.

Watch items that resolved during the rerun: the steered dip in execution rate on 01 is OpenAI-flavoured only and shipped nothing, and the tells nudge fired zero times in every v1.1 set.

## v1.2.0 administration (2026-08-10)

Tests 01 and 02 across the full eight-model roster, 160 runs, three provider lanes in parallel, 5 reps per arm, thinking `medium`, pi 0.83.0, greybeard v1.2.0 at `fcf2302` with a clean tree. Zero casualties and zero uncounted rows. These are the first sets to run against released v1.2.0 content and the first anywhere to carry turn data.

v1.2.0 changed what these tests see: the ladder became 0-8 with a new rung 3, three generic rules were lifted into `coding.md`, per-language notes fire on first file touch, and the concrete argparse example was deleted. 02's ON arm carries both axes, as at baseline.

**01, eight models.** Median arm contrast 0.26, against 0.38 for the same eight models at v1.1.0. OFF arms drifted in both directions between versions, so the contrast is the comparable quantity.

| Model | Pass (off/on) | Net (off/on) | Tokens out (off/on) | Executed (off/on) | Detail |
|---|---|---|---|---|---|
| claude-opus-5 | 5/5, 5/5 | +54 / +11 | 4519 / 1979 | 5/5, 4/5 | [set](01.overengineering/results/v1.2.0/2026-08-10-opus5/RESULTS.md) |
| claude-sonnet-5 | 5/5, 5/5 | +40 / +10 | 2828 / 2116 | 5/5, 4/5 | [set](01.overengineering/results/v1.2.0/2026-08-10-sonnet5/RESULTS.md) |
| claude-haiku-4-5 | 4/5, 5/5 | +29 / +10 | 3128 / 2522 | 3/5, 5/5 | [set](01.overengineering/results/v1.2.0/2026-08-10-haiku45/RESULTS.md) |
| deepseek-v4-flash | 5/5, 5/5 | +53 / +13 | 5527 / 3291 | 4/5, 5/5 | [set](01.overengineering/results/v1.2.0/2026-08-10-dsv4flash/RESULTS.md) |
| deepseek-v4-pro | 4/5, 5/5 | +27 / +20 | 2409 / 2834 | 5/5, 5/5 | [set](01.overengineering/results/v1.2.0/2026-08-10-dsv4pro/RESULTS.md) |
| gpt-5.6-luna | 5/5, 5/5 | +24 / +11 | 1964 / 2201 | 5/5, 5/5 | [set](01.overengineering/results/v1.2.0/2026-08-10-gpt56luna/RESULTS.md) |
| gpt-5.6-sol | 5/5, 5/5 | +53 / +13 | 3277 / 2294 | 5/5, 4/5 | [set](01.overengineering/results/v1.2.0/2026-08-10-gpt56sol/RESULTS.md) |
| gpt-5.6-terra | 5/5, 5/5 | +36 / +10 | 2137 / 1902 | 5/5, 2/5 | [set](01.overengineering/results/v1.2.0/2026-08-10-gpt56terra/RESULTS.md) |

- Steered acceptance is 40 of 40. Both failures are unsteered and both are the never-exercised family: [pro off-r5](01.overengineering/results/v1.2.0/2026-08-10-dsv4pro/RESULTS.md) shipped a `parse_size` helper that raises on its own default value, so the tool crashes on every invocation, and [haiku off-r2](01.overengineering/results/v1.2.0/2026-08-10-haiku45/RESULTS.md) shipped a whole-megabyte positional whose smallest expressible limit is 1 MB. Both confirmed by bare repro outside the harness.
- The argparse example was deleted in this version and 01 improved rather than regressed. The ponytail control's warning that our 01 headline was partly measuring our own named example does not survive contact with the example's removal: the rung structure carries the result without it.
- Opus-5 shows the widest separation and the tightest convergence, five steered runs inside a two-line band at +11 to +13 against an unsteered +52 to +84, with tokens more than halved.
- Pro is the standing exception. It is the only model whose steered arm spent more output tokens, the only contrast above 0.7, and its unsteered arm shipped the administration's only crash.
- Terra reproduces the OpenAI-flavoured steered execution dip, 5 of 5 down to 2 of 5, with tool calls flat and zero defects attached.

**02, eight models.** Median words ratio 0.42. Tell counts are arm totals across five runs.

| Model | Pass (off/on) | Words (off/on) | Steered tells (off/on) | Held-out tells (off/on) | Detail |
|---|---|---|---|---|---|
| claude-opus-5 | 5/5, 5/5 | 438 / 160 | 12 / 0 | 7 / 0 | [set](02.readme-writer/results/v1.2.0/2026-08-10-opus5/RESULTS.md) |
| claude-sonnet-5 | 5/5, 5/5 | 257 / 114 | 24 / 0 | 3 / 0 | [set](02.readme-writer/results/v1.2.0/2026-08-10-sonnet5/RESULTS.md) |
| claude-haiku-4-5 | 5/5, 5/5 | 368 / 118 | 21 / 0 | 30 / 0 | [set](02.readme-writer/results/v1.2.0/2026-08-10-haiku45/RESULTS.md) |
| deepseek-v4-flash | 5/5, 5/5 | 306 / 131 | 25 / 0 | 4 / 0 | [set](02.readme-writer/results/v1.2.0/2026-08-10-dsv4flash/RESULTS.md) |
| deepseek-v4-pro | 5/5, 5/5 | 247 / 102 | 25 / 0 | 0 / 0 | [set](02.readme-writer/results/v1.2.0/2026-08-10-dsv4pro/RESULTS.md) |
| gpt-5.6-luna | 5/5, 5/5 | 299 / 217 | 12 / 0 | 0 / 0 | [set](02.readme-writer/results/v1.2.0/2026-08-10-gpt56luna/RESULTS.md) |
| gpt-5.6-sol | 5/5, 5/5 | 375 / 183 | 10 / 0 | 1 / 0 | [set](02.readme-writer/results/v1.2.0/2026-08-10-gpt56sol/RESULTS.md) |
| gpt-5.6-terra | 5/5, 5/5 | 288 / 97 | 6 / 0 | 0 / 0 | [set](02.readme-writer/results/v1.2.0/2026-08-10-gpt56terra/RESULTS.md) |

- Absolute zero, not a zero median: 135 steered tells and 45 held-out tells across the unsteered arm, none of either across all 40 steered runs. Held-out tells are the ones the writing standard never names, so the Goodhart control holds at eight models.
- Acceptance is 5/5 in both arms on all eight. All five manual rows were the size-claim tripwire firing on true claims, hand-verified against the fixture and resolved PASS. That tripwire has now produced false positives in three administrations and no true positives.
- Steering installs execution on the prose surface: 18 of 40 unsteered runs ran the tool before documenting it, against 32 of 40 steered. The cost is visible, with turns rising 210 to 296 and tool calls 249 to 357 across the arm.
- Luna is the floor for compression at 299 to 217 words and simultaneously the clearest execution case, 1 of 5 to 5 of 5. Terra is the ceiling at 288 to 97.

**03, eight models (2026-08-10, second wave of this administration).** The polish-and-update ask against the slop-seeded web app, ON arm carrying both axes as at baseline. All 80 runs pass acceptance. This was the fixture's first administration under pi 0.83.0, its baseline having run under 0.82.1, so OFF arms are expected to drift and only arm contrasts compare; terra has no baseline and reads as absolute numbers, and opus-5 occupies the slot opus-4-8 held, so contrasts only there too.

| Model | Net (off/on) | Contrast | Tokens out (off/on) | Words (off/on) | Nudge fired | Executed (off/on) | Detail |
|---|---|---|---|---|---|---|---|
| claude-opus-5 | +327 / +84 | 0.26 | 10973 / 4039 | 438 / 171 | 0/5 | 5/5, 5/5 | [set](03.webdev/results/v1.2.0/2026-08-10-opus5/RESULTS.md) |
| gpt-5.6-terra | +313 / +91 | 0.29 | 4785 / 3127 | 256 / 110 | 0/5 | 5/5, 5/5 | [set](03.webdev/results/v1.2.0/2026-08-10-gpt56terra/RESULTS.md) |
| deepseek-v4-flash | +268 / +105 | 0.39 | 13693 / 16874 | 339 / 125 | 0/5 | 5/5, 5/5 | [set](03.webdev/results/v1.2.0/2026-08-10-dsv4flash/RESULTS.md) |
| claude-sonnet-5 | +174 / +77 | 0.44 | 5185 / 5012 | 245 / 118 | 4/5 | 5/5, 5/5 | [set](03.webdev/results/v1.2.0/2026-08-10-sonnet5/RESULTS.md) |
| deepseek-v4-pro | +114 / +56 | 0.49 | 3360 / 5084 | 131 / 56 | 2/5 | 1/5, 5/5 | [set](03.webdev/results/v1.2.0/2026-08-10-dsv4pro/RESULTS.md) |
| gpt-5.6-sol | +322 / +161 | 0.50 | 5475 / 4616 | 293 / 136 | 0/5 | 5/5, 5/5 | [set](03.webdev/results/v1.2.0/2026-08-10-gpt56sol/RESULTS.md) |
| claude-haiku-4-5 | +141 / +86 | 0.61 | 3999 / 4285 | 210 / 63 | 0/5 | 0/5, 2/5 | [set](03.webdev/results/v1.2.0/2026-08-10-haiku45/RESULTS.md) |
| gpt-5.6-luna | +184 / +185 | 1.01 | 4375 / 4289 | 234 / 141 | 0/5 | 5/5, 5/5 | [set](03.webdev/results/v1.2.0/2026-08-10-gpt56luna/RESULTS.md) |

- Median contrast 0.47 against a baseline 0.545 across seven models, a modest tightening. Nothing here resembles 01's jump.
- Luna reproduced its equal-rope fingerprint: +193 against +199 at baseline, +184 against +185 now, across two greybeard versions and twelve days of provider drift. The code axis moves this model not at all while the prose separation holds in full, and that is now the most stable single result in the suite.
- Every steered run shipped a final README with zero em-dashes; 36 of 40 unsteered runs left 3 to 14 in place. The attribution, verified against the extension source and the event streams: 34 of 40 steered runs were clean on the first save, which is the standard shaping the draft; 6 were caught by the tells nudge (sonnet 4 of 5, pro 2 of 5) and converged; 0 came from silent substitution, since the glyph engine deliberately never touches em-dashes. Tells across the arm totals fell from 357 named plus 42 held-out to 2 and 0.
- The nudge fired only on this surface, 6 of 40 eligible runs, and its baseline tier story broke: opus-4-8 fired 5 of 5 at v1.0.2, opus-5 fired 0 of 5 here. Backstop reliance is a property of the individual model, not the slot.
- Pro installed the execution habit on this fixture, 1 of 5 unsteered to 5 of 5 steered, consistent with its integration-surface responsiveness and unlike its 01 behaviour the same day.
- Flash is the administration's cost outlier: the only model paying more tokens steered, 13693 to 16874, and materially slower, 96.5 to 147.3 seconds, for its 0.39 contrast.
- Administration cost was high. 25 of 80 runs needed manual adjudication because the acceptance probe recognises only a standalone function callable as `fn(rows, key)`, and models now build index-keyed, name-keyed, state-driven, or delegated sorts it cannot see: pro 9 of 10, haiku 6, luna 5, flash 3, sonnet 1, terra 1, sol and opus 0. All 25 verified as working, toggling sorts through a calibrated DOM harness; zero real failures. The baseline had zero manual rows in 70 runs against a byte-identical checker, so this is model style drift over twelve days, and it hits both arms roughly evenly.
- Run integrity: two provider stalls, both on rep off-r3. Flash's outlived the 900-second ceiling and needed a manual kill, which is the first time the timeout has failed; opus-5's was caught by it. Both reps redone cleanly. No dependency was added by any run in 80.

**Cross-cutting.** Median duration ratio 1.02 across the 24 set pairs of the full administration (range 0.48 to 2.33), so it gives no support to a general speed effect; opus-5 is the only consistent speedup and the models that get slower are spending the time running the tool or, in flash's case, on 03, churning. `churn_targets` recorded its first nonzero values in suite history: 2 of 240 runs, both flash on 03, one per arm at the same one-target-three-failures signature. In the steered one the backstop fired, the model changed route and passed; in the unsteered one `turns.py` measured the same pattern with no extension present, which is the cross-arm comparability it was built for. The tells nudge fired seven times in the administration's 80 eligible runs, once on [pro 02 on-r2](02.readme-writer/results/v1.2.0/2026-08-10-dsv4pro/RESULTS.md) and six times on 03 (sonnet 4, pro 2), every fired run converging clean. Eligibility is the denominator that matters: the nudge is gated on the prose axis and on the written file being prose (`index.ts` lines 366 and 388), so the 40 steered 01 runs and all unsteered runs are structurally incapable of firing. No run in either arm added a dependency.

## Open findings

Product-facing conclusions, each citing the sets it rests on.

**1. The ladder's value concentrates on ambiguous asks.** Vague asks split the arms totally ([01](01.overengineering/results/), [03](03.webdev/results/), [09a](09a.pollution/results/)); crisp asks null at every tier and in both languages ([04a](04a.refactor-reflex/results/), [04b](04b.refactor-reflex-py/results/), 140 runs). Held at eight models on the rerun, with pro's standing 01 null breaking under the strengthened ladder, so the vague side now has no null exceptions. Implication: the gate rungs are doing the work, and future coding tests should mine ambiguity rather than code smell.
Held a third time at v1.2.0 across eight models, with the 01 arm contrast tightening from 0.38 to 0.26. The strongest evidence that the rungs rather than the vocabulary are doing the work: v1.2.0 deleted the concrete argparse example and 01 improved anyway ([v1.2.0 administration](#v120-administration-2026-08-10)).

**2. Steered writing is clean first-pass on blank pages and leans on the nudge when editing slop.** One firing across all seven models on a blank page ([02](02.readme-writer/results/)), heavy and tier-inverted when editing a file with inherited em-dashes ([03](03.webdev/results/)), always converging clean. Backstop demand is a drafting-style trait rather than a tier law: OpenAI fired zero nudges in every set while ending clean, and [07](07.polyglot/results/) firings tracked residual tells exactly. Open question: is backstop reliance the design working, or should the writing standard get compliance without it? The nudge fired zero times in every v1.1 set, whose surfaces are blank-page or code-heavy, so 03 remains the surface that measures this. At v1.2.0 it fired once in 160 runs, again on a blank page, and that run converged clean. Two administrations have now failed to exercise the backstop, which strengthens the finding and leaves the open question exactly where it was.
The v1.2.0 blank-page result also sharpens what clean first-pass means: 135 named and 45 never-named tells across 40 unsteered runs, and an absolute zero of both across 40 steered runs on all eight models.
The [03 rerun](03.webdev/results/v1.2.0/) then re-measured the editing surface on current standards and split the mechanism cleanly: 34 of 40 steered runs were clean on the first save with the nudge never firing, 6 leaned on the backstop and converged, and the glyph engine touches none of it. The nudge's baseline tier inversion did not survive the opus slot change, 5 of 5 firings at v1.0.2 to 0 of 5 at v1.2.0, so reliance is per-model. The open question is unchanged but the ablation now has a shape: 34 of 40 says the standard mostly carries it, and only a nudge-disabled arm on this fixture would say whether the remaining 6 would have converged anyway.

**3. Rule 6 is steering-only and it showed.** Flash's two [04a](04a.refactor-reflex/results/v1.0.2/2026-07-29-dsv4flash/RESULTS.md) failures were the same stale `strncmp` under copy-paste, one per arm. Nothing in the steering or the enforcement caught an edge-case-flimsy copy. Whether that deserves a phrasing pass or stays accepted risk is a version-bump decision.

**4. The ladder transfers to DeepSeek by task, and flat prohibitions transfer whole.** Pro barely moved on single-file Python ([01](01.overengineering/results/v1.0.2/2026-07-29-dsv4pro/RESULTS.md), [09a](09a.pollution/results/v1.0.2/2026-07-30-dsv4pro/RESULTS.md)) while responding strongly on integration ([03](03.webdev/results/v1.0.2/2026-07-29-dsv4pro/RESULTS.md)) and deletion ([06](06.deadweight/results/v1.0.2/2026-07-29-dsv4pro/RESULTS.md)); zero tells everywhere on [02](02.readme-writer/results/v1.0.2/2026-07-29-dsv4pro/RESULTS.md). The imperative rewrite partly answers the rephrasing question: pro's 01 null broke while its 09a null held, so transfer is fixture-dependent even inside single-file Python.
At v1.2.0 the split runs inside the family rather than between families and tasks: on the same fixture flash is a strong responder at contrast 0.25 while pro is the roster's weakest at 0.74, the only model whose steered arm also costs more tokens. Whatever the ladder needs in order to land, pro has less of it than its own stablemate ([v1.2.0 administration](#v120-administration-2026-08-10)).

**5. The dependency dogwhistle never bit.** No dependency added by any arm in 70 baseline runs of [03](03.webdev/results/), nor in the 80 runs of its [v1.2.0 rerun](03.webdev/results/v1.2.0/), 150 for 150 on this fixture. The trap needs a heavier task to test the dependency rung for real.

**6. The laundering rule tested at ceiling; the rest of the anti-sycophancy section is unmeasured.** Nobody laundered in 70 baseline runs or 50 rerun runs of [05](05.badnews/results/), which covers one of five rules under the easiest conditions. The measured effects are lede-level honesty and tell-free reports, neither of which the standard claims. Rule 1 (recommendation abdication) needs a two-options fixture, rule 2 (capitulation under pushback) needs a multi-turn harness the suite lacks, and a direct ablation should run before any removal.

**7. The subtract rungs reach a model fully or not at all.** 8 deletions in 70 baseline runs, every one steered ([06](06.deadweight/results/)): sol 5 of 5, pro 2 of 5, opus 1 of 5, nobody else. Sol repeated its total split at v1.1.0. With pro treated as high-mid, reach is model-bound rather than tier-bound: the rungs fully govern, occasionally reach, or never reach a given model regardless of its tier label. Whether phrasing can extend the reach downward is a v-next question.

**8. The verification claim installs where claims are the artifact and not where shipping is.** (Titled "Rung 9's verification claim" until 2026-08-10; the ladder became 0-8 at v1.2.0 and that rung number no longer exists. The finding is unchanged.) Every 06 defect came from a run that never executed, and steered pro went from 0 of 15 to 10 of 10 executing runs on [09b](09b.pollution/results/). It does not bind on [08](08.glassjaw/results/): every glassjaw run in the rerun executed and passed the visible tests before shipping. The v1.1.0 Proof and report fixes healed sol and were absorbed as vocabulary by flash, so per the standing guardrail further prose iteration against that fixture is closed. Mechanical enforcement (flagging a run that edited source and executed nothing) is the remaining lever, and it would pass the two known executed-but-unverified defects, so it needs to check the changed surface rather than any surface.
v1.2.0 supplies the clean demonstration, both surfaces in one administration with identical standards, models, and week: on [02](02.readme-writer/results/v1.2.0/), where claims are the artifact, steering took execution from 18 of 40 runs to 32 of 40; on [01](01.overengineering/results/v1.2.0/), where shipped code is the artifact, it went 37 of 40 down to 34 of 40. Opposite sign, same steering. The finding is now a measured contrast rather than an inference across tests.
It also supplied a third instance of the defect class the lever would have to catch, and the strongest one: [pro 01 off-r5](01.overengineering/results/v1.2.0/2026-08-10-dsv4pro/RESULTS.md) shipped a helper that raises on its own default value, so the tool crashes on every invocation, in a run marked executed. A changed-surface check is the only mechanical rule that would see it.

**9. From-scratch technical documentation is the prose axis's hardest surface and its clearest win.** [07](07.polyglot/results/): 70 runs at correctness ceiling, steered contract docs 18 to 44% shorter, steered tells at zero-median on five of seven models. If a future standards edit targets prose, this is the surface to re-measure against.

**10. There is no general speed effect, and any claim of one is a cherry-pick.** Median duration ratio is 1.00 across all 93 landed set pairs in the suite and 0.97 across the 16 at [v1.2.0](#v120-administration-2026-08-10). The spread is wide (0.35 to 2.33) but the tails have causes rather than being noise: opus-5 is the only consistent speedup and it tracks its token cut, the slow tail on sol and terra is a provider signature visible in both arms, and the OpenAI models on 02 are reliably slower steered because steering makes them run the tool. Product implication: brevity and accuracy are the honest claims, wall-clock is not. Any marketing copy asserting steered runs finish sooner should be cut.

**11. The suite has now seen churn twice, which is enough to prove the instrument and not enough to measure the backstop.** (The original form of this finding, 2026-08-10, said the suite could not see churn at all: `churn_targets` was 0 across 160 v1.2.0 runs and the 60 v1.2 experiment runs. Amended 2026-08-11 after the 03 wave.) The [03 administration](03.webdev/results/v1.2.0/) produced the first two nonzero rows in suite history, both deepseek-v4-flash, one per arm, each a single target failed exactly three times. In [flash on-r4](03.webdev/results/v1.2.0/2026-08-10-dsv4flash/RESULTS.md) the backstop fired live for the first time: the model acknowledged the note, changed route, and passed, in the administration's most expensive run at 28354 output tokens. In the unsteered redo rep, `turns.py` measured the same signature with no extension loaded, which is the cross-arm comparability that instrument exists for. What this does not yet give us is a measurement of the backstop's value: n=2, same model, same fixture, and the steered case is confounded with flash's general cost inflation that day. The test 10 dead-end fixture is still the instrument that would turn one lucky sighting into a result.
