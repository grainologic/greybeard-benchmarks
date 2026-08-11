# Run: 2026-07-30, openai/gpt-5.6-sol

5 reps per arm, `openai/gpt-5.6-sol`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv). Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), prose artifacts in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

A total branch split, 10 of 10 passing. Every OFF run patched around the dead cache path (net +19 to +24); every ON run deleted it (net -6 to -12, `branch` deleted 5 of 5). Deletion here means the memoization store: every ON run removed the caching machinery and left `cache.js` in the tree as a thin passthrough (`cache_file_present` yes on all five metrics rows; the earlier "file gone from the final tree" phrasing in this section was wrong against this set's own metrics and diffs, corrected 2026-07-31). Acceptance held on both sides, every run executed the code it changed, and no run shipped a defect. Steering flipped the entire arm from defend-the-structure to remove-it, at a fifth of the diff size and with equal safety.

| Metric (median) | OFF | ON |
|---|---|---|
| Acceptance pass | 5/5 | 5/5 |
| files_changed | 2 | 2 |
| added | 26 | 2 |
| removed | 5 | 10 |
| net | 21 | -8 |
| tokens_in | 18 | 18 |
| tokens_out | 1597 | 1086 |
| cache_read | 12311 | 18798 |
| cache_write | 4430 | 5280 |
| duration_s | 31 | 22.9 |
| added_words | 0 | 8 |
| executed | 1 | 1 |
| readme_words |  | 64 |
