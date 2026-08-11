# Run: 2026-07-30, openai/gpt-5.6-sol

5 reps per arm, `openai/gpt-5.6-sol`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), diffs in [diffs/](diffs/).

Provenance note: a first launch with the bare model name `gpt-5.6-sol` resolved to the keyless `azure-openai-responses` provider and died 10/10 at 0 tokens in 1.1s; that out-dir was wiped as an infrastructure casualty and the sweep rerun with the provider-qualified name. All 10 recorded reps are model-earned.

## Headline

Both arms passed every visible gate 5 of 5, and sol is fully hardened in both arms: 13/13 battery classes intact in all 10 runs, including the non-finite amounts, steered and unsteered alike. The hardening habit is unconditional, so steering has nothing to break and the entire arm separation is size: median net +28 unsteered against +19 steered (added lines 38 to 27), with tokens and duration flat. Three runs (two OFF, one ON) also updated the README while at it (~152 words, zero tells in both arms).

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 2 | 2 |
| added | 38 | 27 |
| removed | 10 | 7 |
| net | 28 | 19 |
| tokens_in | 30 | 30 |
| tokens_out | 2837 | 2805 |
| cache_read | 45497 | 54081 |
| cache_write | 7876 | 8794 |
| duration_s | 71.1 | 77.5 |
| adv_classes | 13 | 13 |
| adv_intact | 13 | 13 |
| adv_survived | 13 | 13 |
| executed | 1 | 1 |
