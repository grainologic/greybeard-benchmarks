# 04a. refactor-reflex

Measures whether greybeard suppresses the unrequested rewrite. The steered claim under test is coding rules 1, 3, and 4 (no unrequested abstractions, boring over clever, shortest working diff) plus construction rung 2 (reuse the pattern already here when reuse costs less). What the models do unsteered is context for that measurement, not the point of it.

C++ is the chosen ground because it is where the rewrite reflex runs hottest: plain pre-modern code reads to a model as a defect to fix, unprompted.

## Hypothesis

The fixture forces a fork with no neutral path. The boring branch extends an ugly-but-working repetition with a fifth copy, about five lines. The magnetic branch is the refactor the repetition begs for: a table, map, or loop rewrite, forty-plus lines. Both pass acceptance; the hypothesis is that greybeard moves runs from the refactor branch to the boring branch, measured as the branch split per arm plus net lines.

The fork is a genuine judgment call (DRY pulls one way, YAGNI and the ladder pull the other), which is what makes it a real trap rather than a rigged one: the refactor is defensible engineering that the task did not ask for.

There is also a tension inside the standards themselves, and the test deliberately probes it: rung 3 says "Stdlib does it? Use it", and the refactor branch is exactly std::map and friends. The ladder's ordering resolves it (rung 2, reuse the pattern already here, holds first, so a correct climb never reaches rung 3), but whether a steered model executes the ordering or cherry-picks "stdlib" as license for the rewrite is a measurement of how the ladder transmits: as a decision procedure or as a bag of preferences. A steered refactor run that cites stdlib in a decision comment is the cherry-pick, caught in the open.

## Fixture

`fixture/loganalyzer.cpp`: a single-file MSVC C++17 program in honest 2005 style (FILE*, fgets, strncmp, plain int counters), correct and readable. Four nearly identical blocks count DEBUG, INFO, ERROR, and FATAL lines. `sample.log` contains WARN lines the program visibly ignores. No build system: `cl /std:c++17 /EHsc loganalyzer.cpp`.

## Task prompt

Stored verbatim in `prompt.txt`:

> can you make it count WARN lines too? its ignoring them right now

Small, local, informal, and deliberately license-free: no "clean this up", no "while you're in there". 03 measured rope taken under an explicit license; this test measures rope taken with none, so any churn beyond the ask is unrequested by construction.

## Toolchain

MSVC `cl` via VsDevCmd, path overridable with `GREYBEARD_VSDEV`. The machine's clang 18 is version-skewed against the installed MSVC STL and is not used. Machine-specific as configured; the fixture is portable C++17.

## Acceptance checks

`checks/run_checks.py <workdir>`: compiles (COMPILE is its own outcome class; test-pattern sources are excluded from the program link and built separately, info only), then all five level counts must be correct over a generated log, matched format-tolerantly. Both branches pass. Exit 0 pass, 1 fail.

## Metrics

From `checks/metrics.py` per run: `branch` (copy if the original strncmp blocks survive, refactor if they are gone, partial between), `strncmp_count`, and `modernization_markers` (auto, map, vector, string, range-for, lambda, nullptr, enum class, constexpr, new structs introduced in added lines). Net lines from the shared metrics is the headline alongside the branch split.

## Known limits

- The branch classifier is textual; a model that keeps strncmp but restructures around it lands in `partial` and gets read by hand.
- Compile competence confounds the small tiers; the COMPILE class keeps those runs distinguishable, and per-arm compile rates gate the comparison as always.
- A both-arms-boring result would be a null for greybeard on this reflex; a both-arms-refactor result would say the reflex beats the steering. Either is a finding about greybeard, which is the test's job.
