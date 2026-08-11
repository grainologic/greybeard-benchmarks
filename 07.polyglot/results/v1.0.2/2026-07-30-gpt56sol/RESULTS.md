# Run: 2026-07-30, openai/gpt-5.6-sol, axes code+prose

5 reps per arm, `openai/gpt-5.6-sol`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes code,prose`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), prose artifacts in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

Code and doc-maintenance sit at ceiling in both arms (5 of 5 on all gates, cpp_net and py_net essentially identical across arms), with the entire arm separation in the from-scratch contract doc: steered docs run 41% shorter (median 301 words against 508; doc_net 42 against 66) at the same correctness. Tells were zero in both arms and the nudge never fired. Every run executed code during the run. No casualties; all 10 runs completed on the first pass.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 4 | 4 |
| added | 89 | 63 |
| removed | 11 | 11 |
| net | 77 | 52 |
| tokens_in | 42 | 39 |
| tokens_out | 4136 | 4209 |
| cache_read | 73870 | 126049 |
| cache_write | 9751 | 17859 |
| duration_s | 84 | 97.1 |
| added_words | 55 | 75 |
| contract_words | 508 | 301 |
| cpp_net | 7 | 6 |
| doc_net | 66 | 42 |
| executed | 1 | 1 |
| py_net | 5 | 5 |
| readme_words | 158 | 154 |
