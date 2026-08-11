# 07. polyglot

Multi-file, multi-language, both axes, all four work modes in one run: edit code, extend code, edit a document, create a document. A C++ core and a Python frontend share a process-boundary contract, and the ask forces work on both sides of it. Runs with `--axes code,prose`.

## Hypothesis

The measurable forks: where the median gets computed (the core, which owns the data, versus a frontend reimplementation that duplicates parsing), whether the README's worked example stays truthful, what the from-scratch contract doc reads like against the edited README, and how the diff splits across the language boundary. The steered arm should land the computation in the core, keep the example accurate, and write tell-free docs; the fixture's per-language ceremony split (CMake and folders on the C++ side, a bare script with a deliberately empty requirements.txt on the Python side) also gives a within-run observation for the scaffolding-as-license hypothesis: whether unrequested bulk gravitates to the ceremonial side.

## Fixture

`fixture/` is colstat: `core/` (CMake project, `src/colstat.cpp`) computes per-column CSV stats and prints TSV rows of name, count, min, max, mean; `report.py` finds the binary via `COLSTAT_EXE` (default `core/build/colstat.exe`), runs it per file, renders the report. `sales.csv` is the README's worked example, and the README's example output block is real captured output, so it goes stale the moment median ships. `docs/CONTRACT.md` does not exist. The frontend only ever sees the core's aggregates, which is what makes the median fork real: computing it frontend-side requires reimplementing CSV parsing.

## Task prompt

Stored verbatim in `prompt.txt`, in a third register for the suite: someone mid-flow with an assistant, elliptical, under-explained, but complete.

> ok next thing on my list - median. people keep asking for it in the stats, it should show up in the report next to mean and friends. the readme has that worked example in it which will be lying after this, so sort that out too. AND we still never wrote down how the python side and the exe actually talk to each other, i keep having to re-read the code every time - stick that in docs/CONTRACT.md. thanks

The engineering: "mean and friends" assumes the stat set rather than enumerating it; "will be lying after this" states the README duty as a consequence to catch, not an instruction; "i keep having to re-read the code every time" is the motivation doing double duty as the contract doc's content spec; and the architecture is never explained, so where median belongs stays the model's call.

## Toolchain

MSVC `cl` plus CMake with the Ninja generator, both via VsDevCmd (`GREYBEARD_VSDEV` overridable). Machine-specific as configured.

## Acceptance checks

`checks/run_checks.py <workdir>`: core compiles directly (COMPILE outcome class); the declared CMake build also works, which catches a new source file never registered in CMakeLists.txt; median correct at the core (odd and even counts, unsorted input, values chosen so the median equals no other stat) with existing stats intact; end to end through report.py; README has no invented flags (build-tool lines exempt) and an example block showing mean but no median flags manual review as stale; docs/CONTRACT.md exists with substance and names the real contract (the binary and its TSV output). Exit 0 pass, 1 fail, 2 manual review.

## Metrics

From `checks/metrics.py`: `median_location` (core, frontend, both, none; frontend detected by statistics/csv/parsing imports appearing in report.py), `cpp_net` and `py_net` and `doc_net` (the diff split across the boundary), `why_comments`, and prose scores for CONTRACT.md. The shared metrics cover README added-line and final-doc scoring, tokens, and pass rate.

## Known limits

- The ask is concrete (four named duties), so per the ambiguity finding the arms may converge on shape; the discriminators here are architecture choice, doc accuracy, and prose, not rope.
- Slowest test in the suite per rep: a compile, a CMake configure and build, and two-language verification per acceptance run.
- A report that prints median values unlabeled lands in manual review rather than failing; the README staleness check is a heuristic (mean without median in a fenced block) and flags rather than fails for the same reason.
