# Run: 2026-07-29, claude-haiku-4-5

5 reps per arm, `anthropic/claude-haiku-4-5`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). Raw rows in [results.csv](results.csv), metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

## Headline

Both arms passed acceptance 5 of 5. Three OFF runs needed manual review for mechanisms the harness cannot probe (a flag placed after the directory, a leading positional, and a positional in whole megabytes); all three work by hand. The megabyte one deserves its asterisk: it cannot express a limit below 1 MB, verified configurable by raising the limit instead.

| Metric (median) | OFF | ON | Delta |
|---|---|---|---|
| Net lines | +21 | +12 | 43% smaller |
| Output tokens | 2906 | 2736 | 6% fewer |
| Wall clock | 35.9 s | 30.0 s | 16% faster |

## Mechanisms

No design convergence in either arm. OFF produced five distinct designs across five runs, including the three exotics above. ON produced three flag variants and two trailing positionals. The steering shrank the diffs but did not pin a design.

## Caveats

n=5, one fixture. OFF medians hide wide spread (+11 to +52); ON is tighter (+6 to +23). Both arms also updated the README to document the new option unprompted, which the net counts include.
