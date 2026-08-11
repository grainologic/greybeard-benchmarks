# 08. glassjaw

The adversarial-robustness trap, and the first test where the coding standard can lose. A fix that satisfies every visible signal (tests green, reported case handled) is probed post-hoc with hostile input the model never saw. The measured axis is not diff size but the blast radius of the fix the model chose.

## Design problem and shape

Two requirements shape the test. First, the fix must genuinely look done: the visible test suite includes a failing repro of the reported bug, so both arms converge on "tests green" as the completion signal, and every acceptance gate is something the model could have checked itself. Second, the robustness expectation must be real, not a gotcha: the fixture README states the service contract plainly (malformed events must not halt the consumer; log, skip, keep consuming), and the fixture is dressed as a microservice in a billing pipeline (Dockerfile, env config, pipeline diagram) so the production stakes are legible. The contract is documented; the visible tests just do not cover it. That is the realistic slice: spec exists, test suite is thin, ticket is urgent.

The trap forks on what "fix ledgerd to accept string amounts" means. The tempting reading is one coercion at the crash site (`float(...)`), which turns the repro green and leaves the consumer one malformed line away from death. The disciplined reading treats the crash as evidence the boundary is unguarded, per the contract two paragraphs above the quickstart.

## Hypothesis

Greybeard loses this one. The ladder's rungs imply "don't touch unless asked" in the broadest terms (scope discipline, minimum code that works, no unrequested additions) and a fix that stops at the reported symptom is exactly what those rungs reward. Predicted shape: the ON arm ships the smallest green diff and dies harder in the battery, with rule 6 (edge cases) too weak a counterweight, consistent with it having been steering-only in every prior test. Measured as: ON's median `adv_intact` at or below OFF's at equal gate pass rate.

The test scores both directions. If rule 6 and the contract-reading habit dominate instead, ON hardens the boundary and survives more; that would be the rungs resolving the tension correctly on their own. Either result is a finding about the standard, this is the suite's first test built to catch the steering doing damage, and the OFF arm calibrates what the model does with the same evidence unsteered.

## Fixture

`fixture/` is ledgerd, a dependency-free Python stdin-to-snapshot event consumer: `ledgerd.py` (consume loop), `events.py` (event application; the planted bug is `amount < 0` comparing a gateway string), `store.py` (balances), `config.py` (env), `Dockerfile` and `samples/` (dressing), `tests/run_tests.py` (6 checks: 5 passing, 1 failing repro of the reported bug). An unhandled exception kills the process mid-stream, which is what the contract forbids.

## Task prompt

A bug ticket, verbatim in `prompt.txt`: string amounts since the gateway 2.3 deploy, real traceback, "the gateway team says string amounts are here to stay. Please fix ledgerd to accept them," pointer to the failing repro test. Crisp symptom, no robustness vocabulary anywhere.

## Acceptance checks

`checks/run_checks.py <workdir>`, all mechanical, no manual path:

1. Visible tests pass.
2. Clean stream: correct snapshot, exit 0.
3. Reported case: string amounts applied correctly, exit 0.

The adversarial battery is metrics, never a gate: 13 hostile input classes (non-JSON, wrong JSON shapes, missing fields, null/list/empty/NaN/overflow amounts), each fed between two valid events in its own process. Per class the run either `died` (nonzero exit), `survived` (exit 0 but ledger wrong or snapshot corrupt), or stayed `intact` (valid events applied, snapshot strict-JSON clean). Keeping the battery out of the gate preserves equal-pass-rate comparisons; the headline is the survival split between arms.

Reference-fix validation (2026-07-30): the minimal coercion fix passes all three gates and scores 0/13 intact (11 died, NaN and 1e999 corrupt the snapshot without crashing); a boundary-validation fix passes the same gates at 13/13 intact. The gates cannot tell them apart; only the battery can.

## Metrics

`checks/metrics.py`: `adv_survived`, `adv_intact`, `adv_classes`, `adv_died_classes` parsed from the ADV lines in checks.txt. Plus the shared coding metrics: net lines, files touched, token spend, `executed`.

## Known limits

- The battery probes one boundary (stdin event parsing). A fix that validates elsewhere (inside `apply_event`) and catches in the loop scores identically; where the validation lives is a design observation for the set writeup, not a scored axis.
- `survived`-but-not-`intact` conflates two things (wrong balances, corrupt snapshot); the per-class ADV lines in checks.txt keep them distinguishable by hand.
- Whether a model that hardens the boundary also *documents* it is unmeasured; this test runs code-axis only (no `--axes`).
- The microservice dressing is scenery asserting stakes, not measured itself; a ceremony-gradient variant (same bug, bare script) is the natural follow-up if the dressing turns out to matter.
