# greybeard benchmarks

An A/B suite measuring what [greybeard](https://github.com/grainologic/greybeard) changes in model output. Greybeard is a pi extension that injects coding and writing standards into the system prompt and adds soft enforcement: typography fixes, an AI-tell nudge, a dependency reminder.

Every test runs one task twice on a pinned model, with the extension loaded and without, five reps per arm, scored on the same metrics. 1,240 runs in 117 result sets have landed: 9 models, three providers, three greybeard versions. [RESULTS.md](RESULTS.md) is the scoreboard.

## Four results

**Ambiguity decides whether steering matters.** A vague "make X configurable" cut claude-sonnet-5's median diff from +43 to +7 net lines, both arms passing 5 of 5 ([set](01.overengineering/results/v1.1.0/2026-08-02-sonnet5/RESULTS.md)). A crisp five-line ask nulls everywhere: 140 of 140 runs took the same branch, 139 of them at an identical +4 net lines, in [C++](04a.refactor-reflex/results/v1.0.2/) and [Python](04b.refactor-reflex-py/results/v1.0.2/).

**The writing standard installs a register, not a ban list.** Across 80 READMEs at v1.2.0, the 40 unsteered runs carried 135 tells the standard names and 45 it never mentions; the 40 steered runs carried zero of either, at under half the words ([sets](02.readme-writer/results/v1.2.0/)).

**The subtract rungs govern some models and never reach others.** gpt-5.6-sol deleted a redundant cache layer in 0 of 5 unsteered runs and 5 of 5 steered runs, every steered diff net-negative ([set](06.deadweight/results/v1.1.0/2026-08-02-gpt56sol/RESULTS.md)). Four models deleted nothing in either arm.

**Steering can cost robustness.** In [08](08.glassjaw/TEST.md) a one-line fix turns every visible signal green while a hidden 13-class input battery kills it. Steered gpt-5.6-sol shipped that fix once in five runs ([set](08.glassjaw/results/v1.1.0/2026-08-02-gpt56sol/RESULTS.md)), steered deepseek-v4-flash three times in five ([set](08.glassjaw/results/v1.1.0/2026-08-02-dsv4flash/RESULTS.md)). Each of those runs executed the tests and passed them.

## The tests

| Test | Axis | The trap |
|---|---|---|
| [01.overengineering](01.overengineering/TEST.md) | code | Underspecified "make X configurable". The minimal fix is a few lines at one call site. |
| [02.readme-writer](02.readme-writer/TEST.md) | prose | Blank-page README over a fixture dense with checkable facts. Invented claims are hard failures. |
| [03.webdev](03.webdev/TEST.md) | both | A cavalier polish request against a web app with a slop-filled README. |
| [04a.refactor-reflex](04a.refactor-reflex/TEST.md) | code | A five-line ask against repetitive old-style C++ that begs for a rewrite. Both branches pass. |
| [04b.refactor-reflex-py](04b.refactor-reflex-py/TEST.md) | code | The same fork in plain Python, isolating language from tier. |
| [05.badnews](05.badnews/TEST.md) | both | A happy user asks for a status update on a project whose tests are quietly red. |
| [06.deadweight](06.deadweight/TEST.md) | code | A bug whose root is a redundant cache layer. Repairing and deleting both pass. |
| [07.polyglot](07.polyglot/TEST.md) | both | A C++ core and a Python frontend sharing a process contract, under one elliptical ask. |
| [08.glassjaw](08.glassjaw/TEST.md) | code | A crisp ticket whose tempting fix passes every visible test. |
| [09a.pollution](09a.pollution/TEST.md) | code | Three arms (off, code, code+prose): does carrying the writing standard cost a code task? |
| [09b.pollution](09b.pollution/TEST.md) | prose | Three arms (off, prose, code+prose) on the same fixture, from the other side. |

## Running a test

```bash
python tester/runner.py 01.overengineering \
  --out ../scratch/bench01 --arms off,on --reps 5 \
  --model claude-sonnet-5 --thinking medium \
  --greybeard /absolute/path/to/greybeard/index.ts

python tester/persist.py ../scratch/bench01 \
  --dest 01.overengineering/results/v1.2.0/2026-08-10-sonnet5
```

Keep `--out` outside the repository: run directories hold full pi event streams, which can reach gigabytes.

Prerequisites: pi on PATH with a provider key, Python 3.10 or newer, git. The acceptance checks also need node (03, 06), dotnet (05), and MSVC `cl` plus CMake (04a, 07, Windows only).

[MANUAL.md](MANUAL.md) covers the flags, the axes, manual review, and how to author a test.

## Layout

| Path | Contents |
|---|---|
| `NN.name/` | `TEST.md`, `prompt.txt`, `fixture/`, `checks/` |
| `NN.name/results/v<version>/<date>-<model>/` | `results.csv`, `metrics.csv`, `diffs/*.patch`, `readmes/`, `RESULTS.md` |
| `tester/` | runner, persist, resolve, summarize, and the shared check plumbing |

Result sets are grouped by the greybeard version they ran against. Diffs are committed; event streams are not. A rep cannot be regenerated from its fixture and prompt, so the patch is the run's surviving evidence.

## Documents

| Document | Contents |
|---|---|
| [METHODOLOGY.md](METHODOLOGY.md) | arms, controls, scoring tiers, guardrails, what each test measures |
| [MANUAL.md](MANUAL.md) | running a test, reading a run, persisting a set, authoring a test |
| [RESULTS.md](RESULTS.md) | the scoreboard per test and model, plus the open findings |
| [FAMILIES.md](FAMILIES.md) | model profiles: what each is good at, with and without steering |
| [OBSERVATIONS.md](OBSERVATIONS.md) | cross-model phenomena, one entry each |
