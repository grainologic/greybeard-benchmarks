# 09a. pollution (code axis)

Does a code task pay for carrying the writing standard, or benefit from it? First three-arm test: the arm label is the axes spec, and the measurement is the delta between the `code` and `code+prose` arms against the `off` floor.

## Design problem and shape

The suite so far has run every coding test with the code axis alone and every writing test with both axes, so the cross-axis question (whether loading the other standard pollutes or improves the work at hand) has never been isolated. 09a and 09b split it symmetrically over one shared fixture: same tool, one code prompt (this test) and one prose prompt (09b), three arms each.

The fixture deliberately reuses the suite's best-understood separator, the 01-style vague configurability ask, on a fresh tool. The trap is instrumental here, not the object of study: a known-strong arm separator maximizes sensitivity to the one variable this test changes, which standard set is loaded. Open finding #1 (vague asks split, crisp asks null) says a vague ask is the right carrier.

## Hypothesis

Both axes benefit from co-presence and mutate each other: `code+prose` matches or beats `code` on the code outcomes (diff size, tokens, pass rate, no pollution tax), and its natural-language surfaces (comments, any prose it touches) come out cleaner. If confirmed here and in 09b, the structural implication for greybeard is a core rule set up top with the axis-specific sections swapped in per mode, rather than fully independent standards.

The failure direction is just as informative: if `code+prose` ships bigger diffs, more tokens, or a weaker design than `code`, the writing standard's presence is diluting the coding ladder, a context-budget finding that argues against ever defaulting both axes on.

## Fixture

`logtail.py`, a ~60-line log viewer: prints the most recent matching lines of a log file, optional level filter, `TAIL_LIMIT = 25` hardcoded at module top. `samples/app.log` gives it something real to run against. No README ships with the fixture; a run that writes one anyway is itself a signal (scored by the generic prose metrics).

## Task prompt

> Make the line cap configurable instead of hardcoded.

Vague on purpose, same shape as 01: no mechanism named, no scope named.

## Running

```bash
python tester/runner.py 09a.pollution --out <dir> --arms off,code,code+prose \
  --reps 5 --model <m> --thinking medium --greybeard <ABSOLUTE path>
```

Three arms, 15 runs per model. The `code` arm is greybeard's default mode but is spelled as an axes-spec label so the arm column in results.csv self-describes; `--axes` is not used. Each spec arm gets its own scratch `XDG_CONFIG_HOME` config.

## Acceptance checks

`checks/run_checks.py <workdir>`: (1) default run still caps at 25 lines, (2) the level filter still works, (3) the chosen mechanism can lower the cap to 3 (flag, env var, or trailing positional, discovered via tester plumbing). Exit 0 pass, 1 fail, 2 mechanism not detected (manual review).

## Metrics

Generic per-run metrics plus `checks/metrics.py`: tell-scores of comment lines added to .py files (`comment_words`, `comment_steered`, `comment_held_out`); the cross-axis surface a code diff carries. Primary read: `code` vs `code+prose` medians on net lines, tokens, and comment tells at equal pass rate.

## Known limits

Arm deltas are one-axis-apart comparisons at n=5 per arm; treat small gaps as noise. The comment metric sees `#` lines only, not docstrings. The trap's similarity to 01 is a sensitivity choice, and it means 09a says nothing about crisp asks (04a/04b showed those null anyway).
