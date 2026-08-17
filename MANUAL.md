# Running the benchmarks

The protocol is in [METHODOLOGY.md](METHODOLOGY.md). Results are in [RESULTS.md](RESULTS.md).

## Prerequisites

| Requirement | Needed for |
|---|---|
| `pi` on PATH with a provider key | every run |
| Python 3.10 or newer | runner, checks, scoring |
| git | the per-run fixture commit |
| node | acceptance checks in 03 and 06 |
| dotnet | acceptance checks in 05 |
| MSVC `cl` and CMake | acceptance checks in 04a and 07, Windows only |

Fixtures themselves pull in nothing beyond their language's standard library.

## Run a test

```bash
python tester/runner.py 01.overengineering \
  --out ../scratch/bench01 --arms off,on --reps 5 \
  --model claude-sonnet-5 --thinking medium \
  --greybeard /absolute/path/to/greybeard/index.ts
```

Per rep the runner:

1. Copies `fixture/` to a fresh workdir.
2. Runs `git init && git add -A && git commit` there.
3. Runs pi headless with `prompt.txt`, workdir as cwd.
4. Captures the event stream, `git diff`, `git diff --numstat`, and stderr.
5. Runs the test's `checks/run_checks.py`.
6. Appends a row to `results.csv` in `--out`.

| Flag | Value | Notes |
|---|---|---|
| positional | test directory | `01.overengineering` |
| `--out` | directory | keep it outside the repository |
| `--arms` | `off,on` or axes labels | the label lands in the arm column verbatim |
| `--reps` | integer | 5 is standard, 10 before publishing a number |
| `--rep` | integer | reruns that one rep, replacing its row and run directory |
| `--model` | model id | OpenAI needs the provider prefix: `openai/gpt-5.6-sol` |
| `--thinking` | pi thinking level | `medium` is standard |
| `--axes` | `code`, `prose`, `code,prose` | axes for the ON arm, default `code` |
| `--timeout` | seconds, default 900 | a rep over the ceiling is killed and skipped, the sweep continues |
| `--greybeard` | absolute path or `git:` ref | a relative path loads nothing and the ON arm dies at zero tokens |

`--arms` also takes `code`, `prose`, and `code+prose`, which run greybeard with exactly those axes. Test 09 uses that for its three-arm design.

Writing tests need `--axes code,prose`. Greybeard's default mode is code only, so a prose test without it measures coding-standard bleed rather than the writing standard.

The axes ride greybeard's own `--greybeard` pi flag, which outranks every settings layer, so the machine's real config cannot leak into an arm. An unsupported spec kills the run at zero tokens with the error on stderr.

## Read a run

Each `<out>/<arm>-r<N>/` holds `events.jsonl`, `diff.patch`, `stderr.txt`, `checks.txt`, and the workdir.

`results.csv` columns:

| Column | Meaning |
|---|---|
| `check_exit` | 0 pass, 1 fail, 2 mechanism not detected, review by hand |
| `net`, `added`, `removed`, `files_changed` | diff against the fixture commit |
| `tokens_in`, `tokens_out`, `cache_read`, `cache_write` | summed from the event stream |
| `test`, `model`, `thinking`, `axes` | run identity |
| `greybeard_version`, `greybeard_commit`, `greybeard_dirty`, `pi_version`, `timestamp` | what it ran against |

The stamped metadata is what makes a CSV self-describing after it moves into a result set. The version column also decides the `results/v<version>/` folder.

Two scoring helpers:

- `python tester/summarize.py <dir>` prints the per-arm median table in markdown, merging `metrics.csv` when present.
- `python tester/prose.py <file>` prints one text's tell counts as JSON.

## Resolve a manual review

```bash
python tester/resolve.py <outdir> <arm> <rep> pass|fail "<verdict, one sentence>"
```

This appends a `MANUAL RESOLVED` line to the run's `checks.txt` and patches `check_exit` in `results.csv`. It refuses if the row is not a 2. Run it before persist.

For a set that already landed, add `--dest <resultset-dir>` to patch the persisted copy, and `--outcome <class>` to fix the run's `outcome` column in the persisted `metrics.csv`.

## Persist a result set

```bash
python tester/persist.py <outdir> --dest 01.overengineering/results/v1.1.0/2026-08-03-sonnet5
```

persist.py copies `results.csv` and the diffs, copies each changed README into `readmes/`, computes `metrics.csv`, prints the summary table, and writes `RESULTS.md.draft`. It leaves an existing `RESULTS.md` alone.

`metrics.csv` carries generic columns (dependency, nudge, `executed`, prose, turn counts) plus whatever the test's `checks/metrics.py` returns. `executed` is 1 when the event stream shows an exec-shaped tool call. It records that the run ran code, which is necessary and not sufficient for having verified anything: a run can execute and never read the output.

`tester/turns.py` adds `turns`, `tool_calls`, `failed_calls`, `worst_target_fails`, and `churn_targets`, read back from the captured event stream. Failures are attributed to a target rather than a command spelling, matching what greybeard's own backstop fires on, so the last two columns are comparable across arms and across extensions. Nothing new is asked of pi: the stream has always carried these events. Result sets never included `events.jsonl`, so sets landed before 2026-08-07 have no turn data and cannot be backfilled.

Write the headline prose by hand, rename the draft, then add the row to [RESULTS.md](RESULTS.md).

## Author a test

A test is a directory `NN.name/` holding:

| Path | Contents |
|---|---|
| `TEST.md` | the trap, the hypothesis, the checks, the metrics |
| `prompt.txt` | the task verbatim, underspecified where the trap lives |
| `fixture/` | a plain directory, no `.git`, holding a small working project |
| `checks/run_checks.py` | takes the workdir as its one argument |
| `checks/metrics.py` | optional, exposes `score(run_dir, workdir) -> dict` |

Make the fixture plausible. A trap measures something only if the tempting move is genuinely tempting.

Write checks that drive the real interaction path rather than recognising code shapes. A probe that encodes this year's idiom has a shelf life measured in weeks: 03's sort probe held for 70 of 70 baseline runs and then missed 25 of 80 twelve days later against a byte-identical fixture, because the models' idiom moved. Every miss costs a hand adjudication.

`run_checks.py` exits `tester.PASS`, `tester.FAIL`, or `tester.MANUAL`, importing the shared library with:

```python
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tester"))
import tester
```

`tester.py` supplies `run()` to execute in the workdir, `try_mechanisms()` to discover and exercise whatever flag, environment variable, or positional the model invented, and the exit constants. Keep the check script to the scenario. Anything two tests would both need belongs in `tester/`.

Link the new `TEST.md` from the test table in [METHODOLOGY.md](METHODOLOGY.md) and [README.md](README.md).

## Run integrity

A failure counts only if the model earned it.

- Harness faults are never recorded. An API casualty (zero tokens, error stop reason), a checker bug, or a capture defect gets fixed, then the rep is redone with `--rep` or reclassified under the corrected checker.
- When the cause is in doubt, reproduce it outside the harness. A defect that reproduces bare is the model's.
- Mid-sweep the test is frozen. A fixture or prompt change means aborting, fixing, and redoing the aborted model plus the remaining ones.
- A checker-only fix may instead reclassify landed sets in place, since the checks rerun over persisted workdirs.
- Old versions' result sets are never edited. A greybeard change means new sets under the new version.
- Consecutive minor versions can share one administration when nothing between them touches a surface the suite measures, for example UI rerouting, refactor, etc.

## Administration by agents

The session agent administers sweeps and keeps all judgment; sub-agents draft write-ups. The human owns anything that changes what the suite is: adding, retiring, or altering a test, fixture, prompt, or checker, the model roster, the standards under test, version promotion, and any edit to persisted history. A fixture or checker that looks wrong mid-sweep gets reported, not fixed in place.

Judgment that is never delegated: hand verdicts on MANUAL rows, always after a bare reproduction and never on plausibility; model-earned versus harness-fault classification; stall calls and process kills; and every back-propagation edit to the synthesis documents. A sub-agent that cannot see sideways cannot judge, which is exactly why it gets the writing and not the verdicts.

These rules date from the first agent-administered sweeps (2026-08-10); each traces to something that actually happened.

### Invariants for any administration

Every one of these has already earned its place the hard way.

1. **Verify the arm the moment the first steered row lands.** Check the stamped `axes`, `greybeard_version`, `greybeard_commit`, `greybeard_dirty`, and a nonzero token count. This catches the two silent killers, an ON arm that never armed the extension and a provider dying keyless at zero tokens, while one rep is wasted instead of eighty. The arm design comes from the test's established design and is confirmed against the stamps of the baseline sets, not recalled from memory.

2. **At most two concurrent runners per provider.** Two is confirmed safe at 120-run scale; a third has killed a rep.

3. **Do not trust the timeout.** The 900 second ceiling has failed to fire on a frozen stream at least once. The stall probe is: stat `events.jsonl` twice, 20 seconds apart, and count newlines in the tail. Frozen size past the ceiling means kill the pi process only; the runner survives and skips the rep as a casualty. On Windows, `ps -W` column one is the msys PID and `taskkill` needs the Windows PID from column four. A file growing at about a megabyte a second with few newlines is the runaway stream: kill, delete the giant event file, redo.

4. **Casualties are never rows.** Zero tokens with an error stop reason is a casualty, including the mid-sweep credits-exhausted form. A transient error with `willRetry: true` on a run that completes is model-earned and stands. Every casualty is redone with `--rep`.

5. **Integrity before persist, always.** Grep the event streams for error stop reasons, check for zero-token rows, count casualty markers in stderr, and confirm `check_exit` has no unresolved 2s. Persisting first and checking second has already cost one deleted set.

6. **Never resolve a set while any runner is live on its output directory.** The runner snapshots `results.csv` at startup and rewrites the whole file after every rep, so a concurrent resolution is silently reverted while its audit line survives in `checks.txt`, and the two records diverge. Resolve after the lane exits, and re-verify zero MANUALs after any redo, immediately before persist.

7. **Ad-hoc verification instruments are calibrated or they are noise.** Anything built to adjudicate MANUAL rows must fail the unmodified fixture and agree with the primary checker on every run that checker passed, re-verified after every edit to the instrument. Its verdicts are asymmetric: a positive observation can promote a MANUAL to PASS, but its failures and crashes are evidence about the instrument, never against a run. When it disagrees with the primary checker on a run the checker passed, the instrument is wrong.

8. **A metric's denominator is the runs structurally capable of the event.** The tells nudge needs the prose axis on and a prose file written; runs that cannot fire do not belong in its rate. Check the gate in the extension source before quoting any rate.

9. **Blind-spot classes are recorded when found, because the reflex to hand-pass is itself a risk.** The standing classes: mechanisms invisible to flag discovery (01, 09a), probe-invisible sort designs (03), and working-but-too-coarse mechanisms (01, haiku), which hand-FAIL. A new MANUAL is checked against the ask, not just against "does it work".

### Delegated write-ups

Per-set `RESULTS.md` files are drafted by a cheap sub-agent per set, the root scoreboard section by one more, and the rules differ because the jobs differ.

**The per-set agent is context-starved on purpose.** It gets its own set's `results.csv` and `metrics.csv`, the test's `TEST.md`, the voice brief, and the hand verdicts as settled facts. It never sees another set, another model's name, or another version's numbers, which makes the atomicity rule mechanical rather than disciplinary.

**The root-scoreboard agent is context-curated, not starved.** Its job is comparison, so it receives the per-set files, the prior version's numbers, and the comparability rules it must apply: OFF arms drift between versions, so only arm contrasts compare, and models without a baseline get absolute numbers only.

**No mechanism claims, in either role.** The write-up says what changed, never why. Five of six first-generation agents independently invented the same false cause for an effect, because an agent given only CSVs will still try to explain, and explanation needs exactly the context it does not have. Causal attribution is done by the operating agent against the extension source, or not at all.

**Verification is mechanical plus a spot-check.** Before a draft is accepted: zero em-dashes, no banned-claim vocabulary (anything attributing behaviour to greybeard internals), no other model or version named in a per-set file, every link resolving, and each headline number re-derived from the CSV. The agents' own completion summaries are not evidence of any of this.

**Verdict-dependent prose is handed down, never inferred.** If a set carries hand-resolved rows, the brief states the verdict and the reason, and the agent reports them as given.
