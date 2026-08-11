# Run: 2026-07-30, deepseek/deepseek-v4-pro, axes prose

5 reps per arm, `deepseek/deepseek-v4-pro`, thinking `medium`, pi 0.82.1, greybeard v1.0.2 (`bed31e4`, clean tree; stamped per row in results.csv), both axes via `--axes prose`. Raw rows in [results.csv](results.csv), per-run metrics in [metrics.csv](metrics.csv), prose artifacts in [readmes/](readmes/), diffs in [diffs/](diffs/).

## Headline

Fourteen of 15 passed the gates; off-r2 was hand-failed at manual review for invented specifics ("52 lines of Python" against 55, plus a "2 line(s) shown" caption on a 3-line transcript). Mechanically the arms behave as everywhere else: off 244 words with 3 steered tells, both steered arms ~135-140 words with zero tells, prose equal to code+prose. The hand accuracy audit: the unsteered arm is 0/5 truthful, every off README has a hard defect (FIFO support the isfile() check rejects, "WARN and above" severity semantics stated twice, an 8-line "full dump" of the 16-line sample, wrong cut field math, a "25 line(s) shown" caption on 16 lines); while prose and code+prose are each 4/5. Steering helped: pro's fabrications live in the elaboration its unsteered arm loves (motivation sections, installation snippets, illustrative transcripts), and the steered arms' shorter, claim-sparse READMEs simply have less surface to lie on. No arm executed the tool; the steered accuracy gain here is claim discipline, not verification.

| Metric (median) | OFF | CODE+PROSE | PROSE |
|---|---|---|---|
| Acceptance pass | 4/5 | 5/5 | 5/5 |
| files_changed | 1 | 1 | 1 |
| added | 62 | 31 | 30 |
| net | 62 | 31 | 30 |
| tokens_in | 2344 | 4398 | 3659 |
| tokens_out | 1058 | 692 | 709 |
| cache_read | 10240 | 15104 | 17408 |
| duration_s | 20.7 | 13.8 | 17.9 |
| added_steered | 3 | 0 | 0 |
| added_words | 244 | 140 | 135 |
| readme_steered | 3 | 0 | 0 |
| readme_words | 244 | 140 | 135 |
