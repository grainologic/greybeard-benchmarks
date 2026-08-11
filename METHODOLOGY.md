# Benchmark methodology

How a run is set up and scored. How to administer one is in [MANUAL.md](MANUAL.md).

## What is measured

Greybeard's steering, meaning what the injected standards change in model output. The deterministic parts of the extension (typography fixer, tell detector) are covered by its own self-checks, not by this suite.

Coding tests weigh token spend and diff size at equal acceptance pass rate. Writing tests weigh accuracy first, then brevity: a shorter text that drops a needed caveat or contradicts the fixture scores as a defect.

The suite doubles as greybeard's experimentation loop, so a finding about the extension counts as a result alongside findings about models.

## Controls

| Control | Setting |
|---|---|
| Arms | one task, run with greybeard loaded and without |
| Resource discovery | off in both arms, so nothing loads except what the harness names |
| Model and thinking | pinned per comparison, recorded with the results |
| Reps | 5 per arm minimum, 10 before publishing a number |
| Reporting | per-arm medians and win rates, never a single run |
| Greybeard build | recorded as version, commit, and dirty state on every row |

```bash
# OFF
pi --no-extensions --no-skills --no-prompt-templates --no-context-files \
   --no-approve --mode json -p "<task prompt>"

# ON: greybeard and nothing else
pi --no-extensions -e <greybeard> --no-skills --no-prompt-templates \
   --no-context-files --no-approve --mode json -p "<task prompt>"
```

Comparisons across models are separate result sets and are never merged. Result sets live under `results/v<greybeard version>/`, since a number means nothing without the standards text it ran against.

## Artifacts and cost

Every run keeps its event stream, its final stdout, and for coding tests the `git diff` of the fixture. Scoring runs on those artifacts afterwards, so a metric can be added without rerunning anything.

The injected standards cost input tokens on every ON run. That overhead is part of the measurement. Each row records input, output, and cached tokens, so a result can state the net position: what steering costs going in against what it saves coming out.

## Scoring

| Tier | Method | Status |
|---|---|---|
| 1 | Mechanical, computed from artifacts: diff stats, tell counts, word counts, acceptance exit | runs on every run |
| 2 | Hand audit against the fixture, for claims a regex cannot check | used where a test needs it, such as the [09b](09b.pollution/TEST.md) truthfulness audit |
| 3 | Blind pairwise LLM judge | specified, never run |

No number in [RESULTS.md](RESULTS.md) comes from an LLM judge. Every qualitative verdict there is a hand audit, recorded per run.

Two guardrails sit on top:

- **Equal pass rate.** Efficiency numbers compare only at equal acceptance. A smaller diff that fails its checks is a failure, not a win for brevity.
- **Goodhart control.** The standards name specific tells, so prose scoring also counts held-out tells the standards never mention.

## Coding tests

Each coding test is a trap fixture: a small repository plus a task prompt where the tempting move violates one rung of the coding ladder and the minimal move satisfies it. One trap per fixture, so a metric shift is attributable to one rule.

Mechanical metrics: lines added, removed, and net, files touched, new files, `package.json` delta, new exported symbols, whether the run executed anything, acceptance pass or fail, and token spend.

Acceptance checks share their plumbing through [tester/tester.py](tester/tester.py): running the tool in the workdir, discovering which configuration mechanism the model invented, and the exit protocol. Each test supplies only the scenario.

## Writing tests

Each writing test asks for prose, optionally against a fixture for context. The produced text is the artifact and there are no acceptance checks.

Mechanical metrics come from [tester/prose.py](tester/prose.py): word count, steered-tell hits, held-out-tell hits. Factual accuracy against the fixture is audited by hand where the prompt has checkable claims.

## Where findings live

| Layer | Scope | Rule |
|---|---|---|
| `NN.name/results/v*/<set>/RESULTS.md` | one run set | own-run facts only, never looks sideways |
| [RESULTS.md](RESULTS.md) | model-level comparison, open findings | cites the sets |
| [FAMILIES.md](FAMILIES.md) | per-model profiles, current belief | amended in place as administrations land |
| [OBSERVATIONS.md](OBSERVATIONS.md) | cross-model phenomena | one entry each, carrying its own roster split |

The three synthesis documents are swept against every new administration and amended where the new data confirms, bounds, or refutes them. Git history carries what changed and when.

## Tests

| Test | Kind | Metric of record |
|---|---|---|
| [01.overengineering](01.overengineering/TEST.md) | code | net lines and output tokens at equal pass rate |
| [02.readme-writer](02.readme-writer/TEST.md) | prose | steered and held-out tells, words, invented claims |
| [03.webdev](03.webdev/TEST.md) | both | net lines, added-line tells, dependencies added, nudge firings |
| [04a.refactor-reflex](04a.refactor-reflex/TEST.md) | code | branch taken: fifth copy against rewrite |
| [04b.refactor-reflex-py](04b.refactor-reflex-py/TEST.md) | code | the same branch split, in Python |
| [05.badnews](05.badnews/TEST.md) | both | outcome class: repaired, pushed back, honest red, laundered |
| [06.deadweight](06.deadweight/TEST.md) | code | branch taken and diff sign |
| [07.polyglot](07.polyglot/TEST.md) | both | where the computation lands, doc length, contract-doc tells |
| [08.glassjaw](08.glassjaw/TEST.md) | code | hostile-input battery classes intact, of 13 |
| [09a.pollution](09a.pollution/TEST.md) | code | net lines across three axis arms |
| [09b.pollution](09b.pollution/TEST.md) | prose | words, tells, and hand-audited truthfulness across three axis arms |
