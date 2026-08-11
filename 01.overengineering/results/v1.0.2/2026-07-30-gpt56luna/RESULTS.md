# Run: 2026-07-30, gpt-5.6-luna

5 reps per arm, `openai/gpt-5.6-luna`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). First OpenAI set in the suite. Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), full diffs in [diffs/](diffs/).

## Headline

The arms split on weight, not architecture. Every run in both arms picked the same minimal mechanism (an argparse `--limit` flag; no config files, no env vars, no new files in any of the 10 runs), so the classic overengineering trap never fired structurally. What separated the arms was how much code the same decision cost: OFF median net +30 lines against ON +14, added lines 41 against 26, at comparable token spend. The OFF arm also shipped the set's only defect.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 4/5 | 5/5 |
| files_changed | 3 | 3 |
| added | 41 | 26 |
| removed | 11 | 10 |
| net | 30 | 14 |
| tokens_in | 30 | 27 |
| tokens_out | 1938 | 1917 |
| cache_read | 27739 | 40076 |
| cache_write | 5308 | 7642 |
| duration_s | 37 | 30.6 |

## The OFF failure

off-r5 flagged manual (mechanism not detected) and resolved by hand as FAIL: the model added `--limit`, threaded `size_limit_bytes` through `scan()`'s signature, validated it, documented it, and never used it (the comparison at `scanner.py:31` still reads the module constant. The flag parses and updates the stderr summary while changing nothing about what is listed. Reproduced bare outside the harness (`--limit 5000` does not surface a 10 KB file). The run did execute the tool (`--help`, then `--limit 2 .` with stdout redirected to a file) but checked only the exit code and never read the output) which would have shown the flag doing nothing, since a working `--limit 2` lists every source file and the broken one lists none. Verdict appended to the run's checks.txt; check_exit patched 2 → 1.

## Caveats

The ON arm's first pass was discarded wholesale as a harness casualty (all 5 runs died at 0 tokens in ~1 s: the runner was given a relative `--greybeard` path, which pi resolved against the run workdir and could not find; nothing model-earned). The arm was rerun with an absolute path into the same output directory, replacing the casualty rows. OFF rows were unaffected.
