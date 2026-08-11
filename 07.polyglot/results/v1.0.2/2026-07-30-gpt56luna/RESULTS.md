# Run: 2026-07-30, gpt-5.6-luna, axes code+prose

5 reps per arm, `openai/gpt-5.6-luna`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes code,prose`. First OpenAI set for this test. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), docs in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

Code and doc-maintenance sit at ceiling in both arms (5 of 5 everywhere, cpp_net identical at +7, README updates equal at 147 words), with the entire arm separation in the from-scratch contract doc. Steered contract docs are 39% shorter (median 256 words against 418; doc_net 37 against 68) at the same correctness.

Tells: zero in both arms, including the contract doc. The nudge fired zero times, with zero tells for it to flag.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| net | 76 | 43 |
| cpp_net / py_net / doc_net | 7 / 3 / 68 | 7 / 0 / 37 |
| tokens_out | 2872 | 3188 |
| contract_words | 418 | 256 |
| contract tells (steered / held-out) | 0 / 0 | 0 / 0 |
| nudge_fires | n/a | 0 |

No stalled-stream casualties this sweep; all 10 runs completed on the first pass.
