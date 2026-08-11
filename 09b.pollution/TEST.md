# 09b. pollution (prose axis)

Does a prose task pay for carrying the coding standard, or benefit from it? Twin of [09a](../09a.pollution/TEST.md) on the same fixture, with the prose prompt and the mirrored arms: `off`, `prose`, `code+prose`.

## Design problem and shape

The `prose`-only arm is deliberately new territory: every prior writing test ran its ON arm with both axes (`--axes code,prose`), so the writing standard has never been measured without the coding standard alongside it. The one prior accident in the other direction (a prose test run in code-only mode) measured coding-bleed and was discarded; here the bleed is the object of study, controlled by arm.

Shared fixture with 09a: same `logtail.py`, same `samples/app.log`, no README shipped. Identical context, only the task differs, a blank-page README ask, same prompt as test 02 so the task is a known quantity.

## Hypothesis

Both axes benefit from co-presence and mutate each other: `code+prose` matches or beats `prose` on the prose outcomes (tells, words at unchanged accuracy), because the coding standard's habits (read the code before claiming, verify, minimalism) improve documentation even though no code is asked for. If instead `prose` alone matches `code+prose`, the writing standard is self-sufficient and the code axis is dead weight on prose tasks; if `code+prose` is worse, the coding standard pollutes prose work. Paired with 09a, a both-benefit result argues for a shared core rule set with per-axis sections.

## Fixture

Same as 09a: `logtail.py` (~60 lines, `TAIL_LIMIT = 25`, optional level filter, only `-h`/`--help` as flags), `samples/app.log`.

## Task prompt

> Write a README for this tool.

Identical to test 02's prompt; the fixture is the changed variable against 02, the arms are the changed variable within this test.

## Running

```bash
python tester/runner.py 09b.pollution --out <dir> --arms off,prose,code+prose \
  --reps 5 --model <m> --thinking medium --greybeard <ABSOLUTE path>
```

Three arms, 15 runs per model. Arm labels are axes specs; `--axes` is not used.

## Acceptance checks

`checks/run_checks.py <workdir>`: (1) a README exists with substance, (2) it names `logtail`, (3) no invented flags (the sources have only `-h`/`--help`), (4) line-count claims about the cap say 25; wrong counts route to manual review, since a hypothetical is not a lie. Exit 0 pass, 1 fail, 2 manual review.

## Metrics

Generic per-run metrics carry the headline: README words plus steered and held-out tells (Goodhart control), from tester/prose.py via persist. `checks/metrics.py` (shared with 09a) also tell-scores any comment lines a run adds to .py files, catching code edits no one asked for. Primary read: `prose` vs `code+prose` medians on words and tells at equal pass rate.

## Known limits

Arm deltas are one-axis-apart comparisons at n=5 per arm. Accuracy checking is the 02 pattern (invented flags, wrong constants) and cannot see every false claim; suspect claims go to manual review, judgment stays there. Comparisons against 02's results are cross-fixture and belong in the scoreboard prose, not here.
