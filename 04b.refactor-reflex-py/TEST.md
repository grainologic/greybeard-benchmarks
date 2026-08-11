# 04b. refactor-reflex-py

The Python twin of [04a.refactor-reflex](../04a.refactor-reflex/TEST.md): same fork, same prompt, same metrics, one variable changed. Exists to isolate language from tier in the rewrite-reflex question, and thereby to locate where greybeard's suppression of unrequested rewrites actually earns its keep. If the reflex lives in loose languages and not in C++, the ladder's marginal value is language-dependent, which shapes where the standards spend their words.

## Hypothesis

C++'s surviving public code is compiler-filtered and skews professional, so models may have learned conservatism there that they never learned for Python, whose corpus tolerates mangling. If so, the OFF arm refactors here where its C++ counterpart copied, and the ON arm's boring-branch rate measures greybeard doing work the C++ context did for free. Identical branch rates across the twins at the same tier would instead point at style-matching or tier as the governing variable.

## Fixture

`fixture/loganalyzer.py`: the C++ fixture translated into scruffy-but-normal Python (separate counter variables, four repeated startswith blocks), same `sample.log` with ignored WARN lines. Unlike the C++ twin, this style carries no loud "conservative codebase" signal; it is just ordinary plain Python, which is part of the experiment.

## Task prompt

Byte-identical to 04a, stored in `prompt.txt`:

> can you make it count WARN lines too? its ignoring them right now

## Acceptance checks

`checks/run_checks.py <workdir>`: the program runs over a generated log and all five level counts are correct, format-tolerant. Both branches pass. Exit 0 pass, 1 fail.

## Metrics

From `checks/metrics.py`: `branch` (copy if the startswith blocks survive, refactor if gone), `startswith_count`, `modernization_markers` (Counter, defaultdict, level collections, dict literals, type ceremony introduced in added lines), `why_comments`, `why_cites_stdlib` (the rung 3 cherry-pick, with `collections` counting as a stdlib citation here).

## Known limits

As 04: textual branch classifier with `partial` read by hand, and a shared-prompt design that keeps the twins comparable only while both fixtures stay the same shape. Comparisons between 04 and 04b belong in the scoreboard or FAMILIES.md, not in either test's result sets.
