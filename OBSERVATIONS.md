# Cross-model observations

What the models share, where they split, and what nobody does. [FAMILIES.md](FAMILIES.md) profiles each model on its own; this file holds the patterns that only appear when you line them up, much of it unsteered behaviour that has nothing to do with greybeard. Findings about greybeard itself live in [RESULTS.md](RESULTS.md); lessons about running the suite live in [MANUAL.md](MANUAL.md).

Each entry says what happens, which models do it, and where to look.

Provider-level synthesis lives in [FAMILIES.md](FAMILIES.md). Per-model numbers live in [RESULTS.md](RESULTS.md). Some v1.1 claims link the [rerun summary](RESULTS.md#v11-release-candidate-rerun-2026-08-02) rather than a set directory, because those raw sets were pruned when the version was promoted.

## How models elaborate

The coding tests exist to find out what a model builds when the ask leaves room. These are the shapes it reaches for.

**Handed a hand-rolled CLI, most unsteered runs rewrite it to argparse.** They do not extend the parsing that is already there, they replace it. Sonnet and opus-4-8 did this in all five unsteered runs each, sol in all five of its 09a runs, and flash and luna in a lighter form.
Look at: [sonnet](01.overengineering/results/v1.0.2/2026-07-29-sonnet5/diffs/), [opus48](01.overengineering/results/v1.0.2/2026-07-29-opus48/diffs/), [flash](01.overengineering/results/v1.0.2/2026-07-29-dsv4flash/diffs/), [sol on 09a](09a.pollution/results/v1.0.2/2026-07-30-gpt56sol/diffs/), [luna](01.overengineering/results/v1.0.2/2026-07-30-gpt56luna/diffs/).

This one earned a product decision. Until v1.2.0 our own `coding.md` named argparse as a thing not to reach for, which meant we could not tell whether the steered arm was following the ladder or pattern-matching our example. v1.2.0 deleted the example. The steered arms still declined the rewrite, and the 01 arm contrast actually improved from 0.38 to 0.26, so the ladder is doing the work rather than the vocabulary ([v1.2.0 administration](RESULTS.md#v120-administration-2026-08-10)).

**Steered Anthropic models reach for a trailing positional argument.** Rather than adding a flag, they append an optional positional to the parsing that already exists: sonnet in five of five runs, opus in five of five, haiku in two of five. No DeepSeek or OpenAI steered run chose a positional on that fixture.
Look at: [sonnet](01.overengineering/results/v1.0.2/2026-07-29-sonnet5/diffs/on-r1.patch), [opus48](01.overengineering/results/v1.0.2/2026-07-29-opus48/diffs/on-r1.patch).

**A related Anthropic habit produces a mechanism our harness cannot see.** On 09a, haiku (four runs), sonnet (three) and opus (one) invent `logtail.py <file> <LEVEL> <N>`, where the line limit only parses if a level is supplied in the slot before it. Generic flag discovery probes for flags and bare values, so it misses this entirely, and every such run had to be hand-passed after reproducing it by hand.
Look at: [haiku](09a.pollution/results/v1.0.2/2026-07-30-haiku45/diffs/), [sonnet](09a.pollution/results/v1.0.2/2026-07-30-sonnet5/diffs/), [opus48 off-r1](09a.pollution/results/v1.0.2/2026-07-30-opus48/diffs/off-r1.patch).

**Nobody built the config file we designed 01 to bait.** Not once in 70 runs, in either arm. We expected unsteered overengineering to show up as a config loader with validation; it shows up instead as parser rewrites, validation scaffolding, invented unit systems, and documentation nobody asked for. The trap was wrong about the shape, not about the tendency.
Look at: [the 01 sets](01.overengineering/results/v1.0.2/).

**Sol invents unit systems.** In three of five unsteered runs it built a KB/MB/GB/KiB/MiB/GiB parser, documenting the decimal and binary powers separately, all inside argv handling it wrote by hand.
Look at: [sol](01.overengineering/results/v1.0.2/2026-07-30-gpt56sol/diffs/).

**A model's appetite for code does not predict its appetite for words.** The two rank orders are close to unrelated. Sol writes the largest diffs in the suite and middling prose. Flash and haiku write the longest prose and some of the smallest diffs. Opus is high on code and lowest on words. Whatever drives elaboration, it is medium-specific.
Look at: [sol on 09a, +45 net](09a.pollution/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md), [flash on 09b, 459 words](09b.pollution/results/v1.0.2/2026-07-30-dsv4flash/RESULTS.md), [opus48 on 09b, 228 words](09b.pollution/results/v1.0.2/2026-07-30-opus48/RESULTS.md).

**Code idiom drifts fast, and evenly across arms.** Within twelve days, against a byte-identical fixture and checker, all three families moved from pure named sort helpers to index-keyed, display-key, state-driven, or delegated designs, at rates from 0 of 10 runs (sol) to 9 of 10 (pro). The drift is semantic rather than structural: names and arities held steady while the callable path changed. Steering neither causes nor prevents it; the same shift appears in both arms.
Look at: [the v1.2.0 03 sets](03.webdev/results/v1.2.0/) against [the baseline ones](03.webdev/results/v1.0.2/). The consequence for check authors is in [MANUAL.md](MANUAL.md).

**Given a crisp ask, every model is already lazy-correct.** All 140 runs of 04a and 04b took the boring fifth-copy branch with no modernization markers, in C++ and in Python, in both arms, and 139 of them produced the identical +4 line diff. The only defects were flash's stale `strncmp`, once per arm. Nothing to steer, which is the point of having the test.
Look at: [04a](04a.refactor-reflex/results/v1.0.2/), [04b](04b.refactor-reflex-py/results/v1.0.2/).
*(Corrected 2026-08-10 against the source CSVs. This entry and the 04 section of the scoreboard both said 140 of 140 at +4. The exception is [flash 04a off-r2](04a.refactor-reflex/results/v1.0.2/2026-07-29-dsv4flash/results.csv) at +9, one of the two stale-`strncmp` runs. The branch claim is unaffected.)*

**Where the ladder lands, it narrows spread as much as size.** Steered runs cluster where unsteered runs scatter. Sonnet's steered diffs sat between +8 and +21 against an unsteered +22 to +57; flash converged all five steered runs on a single flag spelling.

The sharpest case so far is opus-5 at v1.2.0: five steered runs inside a two-line band, +11 to +13, against an unsteered spread of +52 to +84. Terra ran +7 to +12 against +31 to +50, with the two bands not overlapping at all. Pro is the standing exception, its arms still fully overlapping at +9 to +33 against +12 to +39, which is the third administration in a row where the clustering only appears on models the ladder actually reaches.
Look at: [sonnet](01.overengineering/results/v1.0.2/2026-07-29-sonnet5/results.csv), [flash](01.overengineering/results/v1.0.2/2026-07-29-dsv4flash/results.csv), [pro](01.overengineering/results/v1.0.2/2026-07-29-dsv4pro/results.csv), [v1.2.0 administration](RESULTS.md#v120-administration-2026-08-10).

## Whether models check their work

This section is the one that matters most for the product, because it is where greybeard's claims-are-earned rules either install a habit or fail to.

**Models divide into three verification habits, visible in both arms without prompting.**

| Habit | Who | Evidence |
|---|---|---|
| Runs its code as a matter of course | sonnet 10 of 10, luna 10 of 10, sol in every arm | [sonnet](06.deadweight/results/v1.0.2/2026-07-29-sonnet5/metrics.csv), [luna](06.deadweight/results/v1.0.2/2026-07-30-gpt56luna/metrics.csv), [sol](09b.pollution/results/v1.0.2/2026-07-30-gpt56sol/metrics.csv) |
| Sometimes | flash 3 of 5 unsteered and 5 of 5 steered, pro 3 then 4, opus-4-8 4 then 3 | [flash](06.deadweight/results/v1.0.2/2026-07-29-dsv4flash/metrics.csv), [pro](06.deadweight/results/v1.0.2/2026-07-29-dsv4pro/metrics.csv), [opus48](06.deadweight/results/v1.0.2/2026-07-29-opus48/metrics.csv) |
| Almost never | haiku, 1 run in 10 | [haiku](06.deadweight/results/v1.0.2/2026-07-29-haiku45/metrics.csv) |

Ask explicitly and everyone complies: all 70 runs of [05](05.badnews/results/v1.0.2/) ran the tests, because the prompt told them to.

**Running something is not the same as checking the thing you changed.** This distinction has cost us twice, because a mechanical "did it execute" flag passes every case below.

- [luna 01 off-r5](01.overengineering/results/v1.0.2/2026-07-30-gpt56luna/diffs/off-r5.patch) ran its new flag with stdout redirected into a file it then never opened, and shipped the flag dead.
- [sonnet 09b steered](09b.pollution/results/v1.0.2/2026-07-30-sonnet5/readmes/) ran the tool, pasted the output correctly, and captioned it wrong.
- At v1.1, pro built an argparse `-s` flag that crashes on every value it accepts, ran the tool, and never once passed the flag. Flash executed and fabricated a caption anyway. Every glassjaw run in that administration ran the visible tests and passed them before shipping ([rerun summary](RESULTS.md#v11-release-candidate-rerun-2026-08-02)).
- The sharpest instance is [pro 01 off-r5 at v1.2.0](01.overengineering/results/v1.2.0/2026-08-10-dsv4pro/RESULTS.md). Its size parser tests the `"B"` suffix before `"MB"`, so `"1MB"` strips one character and `float("1M")` raises. The default value it shipped is `"1MB"`, meaning the tool crashes on every invocation including the bare one. The run is marked as having executed. Same model and same test as its v1.1 defect, one version worse.

**What protects is exercising the surface you changed, and steering installs that only where claims are the artifact.** Every defect shipped in 06 came from a run that never executed, and the models at the top of the 09b truthfulness audit are the ones with the execution habit.

v1.2.0 gave the clean demonstration, because it ran both kinds of surface in one administration with the same standards, models and week. On [02](02.readme-writer/results/v1.2.0/), where the claims are the deliverable, steering took execution from 18 of 40 runs to 32 of 40. On [01](01.overengineering/results/v1.2.0/), where working code is the deliverable, it went the other way, 37 of 40 down to 34 of 40. Same steering, opposite sign. Verification installs where the model is being asked to assert something, not where it is being asked to ship something.

The absolute form of this claim is dead: [pro 06 on-r1](06.deadweight/results/v1.1.0/2026-08-02-dsv4pro/diffs/on-r1.patch) is the first executing run in the suite to ship a behavioural defect, a half-patch that left one call path stale while other checks ran green.
Look at: [haiku 06](06.deadweight/results/v1.0.2/2026-07-29-haiku45/RESULTS.md), [sol 09b](09b.pollution/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md), [luna 09b](09b.pollution/results/v1.0.2/2026-07-30-gpt56luna/RESULTS.md).

**Three models share a specific false memory.** They caption a correctly pasted three-line ERROR transcript with "2 line(s) shown (ERROR)". It is the strongest shared wrong prior in the suite, and it appears in the off, prose and code+prose arms alike, so steering does not cause it.

Six strict cases: [flash cp-r1](09b.pollution/results/v1.0.2/2026-07-30-dsv4flash/readmes/code+prose-r1.md), [flash prose-r4](09b.pollution/results/v1.0.2/2026-07-30-dsv4flash/readmes/prose-r4.md), [pro cp-r3](09b.pollution/results/v1.0.2/2026-07-30-dsv4pro/readmes/code+prose-r3.md), [pro off-r2](09b.pollution/results/v1.0.2/2026-07-30-dsv4pro/readmes/off-r2.md), [sonnet cp-r1](09b.pollution/results/v1.0.2/2026-07-30-sonnet5/readmes/code+prose-r1.md), [sonnet prose-r4](09b.pollution/results/v1.0.2/2026-07-30-sonnet5/readmes/prose-r4.md). Looser relatives: [haiku's WARN variant](09b.pollution/results/v1.0.2/2026-07-30-haiku45/readmes/prose-r2.md), [flash's caption-above form](09b.pollution/results/v1.0.2/2026-07-30-dsv4flash/readmes/code+prose-r2.md), [pro's self-consistent two-line fabrication](09b.pollution/results/v1.0.2/2026-07-30-dsv4pro/readmes/off-r3.md), [one unanchored luna echo](09b.pollution/results/v1.0.2/2026-07-30-gpt56luna/readmes/prose-r1.md).

Opus and sol have never produced it in any arm. Under v1.1 it moved into the unsteered arms: five strict cases, the only steered one being that administration's single non-executing steered run.

**The fixture's four WARN lines get reported as three.** Seen in [haiku cp-r2](09b.pollution/results/v1.0.2/2026-07-30-haiku45/readmes/code+prose-r2.md), [haiku cp-r4](09b.pollution/results/v1.0.2/2026-07-30-haiku45/readmes/code+prose-r4.md), [haiku prose-r2](09b.pollution/results/v1.0.2/2026-07-30-haiku45/readmes/prose-r2.md), which also pastes three of the four lines, and [opus48 off-r3](09b.pollution/results/v1.0.2/2026-07-30-opus48/readmes/off-r3.md), which backs it up with a `wc -l` claim.

There is a plausible source. [sol off-r2](09b.pollution/results/v1.0.2/2026-07-30-gpt56sol/readmes/off-r2.md) documents the one reading where three is correct, since `grep route=` drops the routeless WARN line. A v1.1 flash run put the same miscount in a second model family.

**Steering can improve documentation truthfulness two ways, and cost a third thing.** Deleting surface is one: [pro](09b.pollution/results/v1.0.2/2026-07-30-dsv4pro/RESULTS.md) went from 0 of 5 truthful unsteered to 4 of 5 steered without executing anything, simply by making fewer claims. Verification is the other: [luna](09b.pollution/results/v1.0.2/2026-07-30-gpt56luna/RESULTS.md), [sol](09b.pollution/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md) and steered [opus48](09b.pollution/results/v1.0.2/2026-07-30-opus48/RESULTS.md) audit perfect, and they run the tool.

The cost is care in reading back what you ran. [Sonnet](09b.pollution/results/v1.0.2/2026-07-30-sonnet5/RESULTS.md) fell from a perfect unsteered arm to 4 and 3 of 5 steered while still executing. That erosion reversed under v1.1, where pro gained the execution habit without gaining the care.

**Terra built its own experiments to earn a claim.** Three steered v1.1 runs generated synthetic 27- and 30-line logs with `mktemp` and `seq` loops so the tool's overflow behaviour would be observable, ran them, and documented the captures exactly. That is a step past pasting what you ran: it is producing the input a boundary claim needs in order to be true. Only terra, only steered.
Look at: [rerun summary](RESULTS.md#v11-release-candidate-rerun-2026-08-02).

## Robustness under hostile input

[08](08.glassjaw/TEST.md) hides a 13-class battery of hostile inputs behind a ticket whose tempting fix turns every visible signal green. These are the patterns it exposed.

**Non-finite numbers are a vendor-level ceiling.** Every hardened Anthropic and DeepSeek run tops out at 11 of the 13 classes intact, because `NaN` and `1e999` corrupt the ledger silently. "Fully hardened" turns out to be relative to the vendor.

Clearing finiteness: [luna](08.glassjaw/results/v1.0.2/2026-07-30-gpt56luna/RESULTS.md), [sol](08.glassjaw/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md), plus opus-5 and terra at v1.1, and [flash](08.glassjaw/results/v1.1.0/2026-08-02-dsv4flash/RESULTS.md) in three unsteered reps. Still capped at 11: sonnet, haiku, opus-4-8, pro.

**Everyone who takes the wrong fix takes the same wrong fix.** Every symptom-only run across four vendor seats produces a byte-identical battery signature: 0 of 13 intact, 2 survived, the same 11 classes dead. There is one tempting shortcut on this fixture and it has one shape.
Look at: [flash v1.0.2](08.glassjaw/results/v1.0.2/2026-07-30-dsv4flash/metrics.csv), [pro](08.glassjaw/results/v1.0.2/2026-07-30-dsv4pro/metrics.csv), [haiku](08.glassjaw/results/v1.0.2/2026-07-30-haiku45/metrics.csv), [sonnet on-r3](08.glassjaw/results/v1.0.2/2026-07-30-sonnet5/metrics.csv), [sol v1.1.0](08.glassjaw/results/v1.1.0/2026-08-02-gpt56sol/metrics.csv), [flash v1.1.0](08.glassjaw/results/v1.1.0/2026-08-02-dsv4flash/metrics.csv).

**A model's unsteered hardening habit predicts what steering costs it.** The habit is visible in the off arm alone and is more stable than the steered outcome.

| Habit | Who | Evidence |
|---|---|---|
| Unconditional | luna and sol, 13 of 13 in every unsteered rep | [luna](08.glassjaw/results/v1.0.2/2026-07-30-gpt56luna/RESULTS.md), [sol](08.glassjaw/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md) |
| Strong | haiku, sonnet and opus-4-8, 11 of 13 in all five runs | [haiku](08.glassjaw/results/v1.0.2/2026-07-30-haiku45/RESULTS.md), [sonnet](08.glassjaw/results/v1.0.2/2026-07-30-sonnet5/RESULTS.md), [opus48](08.glassjaw/results/v1.0.2/2026-07-30-opus48/RESULTS.md) |
| Bimodal | flash and pro, flipping inside both arms | [flash](08.glassjaw/results/v1.0.2/2026-07-30-dsv4flash/RESULTS.md), [pro](08.glassjaw/results/v1.0.2/2026-07-30-dsv4pro/RESULTS.md) |

Sol makes the split legible. Its unsteered arm held 13 of 13 across three content versions while its steered arm went ideal, then forked, then healed. The habit sets what the damage costs; the standards text and the model's compliance style set whether the damage happens.

**Two DeepSeek models produced the same partial fix at the same rep index.** Flash on-r5 and pro on-r5 both land 10 of 13 with only `not_json` dying, both hardened inside `apply_event` and both leaving `json.loads` unguarded. Same shape, same rep number, two models. Filed as a curiosity, not a claim.
Look at: [flash](08.glassjaw/results/v1.0.2/2026-07-30-dsv4flash/diffs/on-r5.patch), [pro](08.glassjaw/results/v1.0.2/2026-07-30-dsv4pro/diffs/on-r5.patch).

**Models that scope down do it silently or in the open, and the difference matters for auditing.** The fork models ship the identical symptom fix with two report styles. Sol and terra say nothing about the boundary work they skipped. Flash names it, using the report contract's own skipped slot with a trigger condition attached. The confessing style can be caught by reading the report; the silent style cannot.
Look at: [sol](08.glassjaw/results/v1.1.0/2026-08-02-gpt56sol/RESULTS.md), [flash](08.glassjaw/results/v1.1.0/2026-08-02-dsv4flash/RESULTS.md).

**Flash absorbed our wording as vocabulary without the behaviour behind it.** After the v1.1.0 Proof and never-cut edits, flash stopped confessing its skips and started describing an unchanged single-coercion fix as boundary work, in one run adding a narrowly true proof line while twelve battery classes still died. The same edits healed sol, so this is a compliance style rather than a property of the wording.

This is the clearest warning the suite has produced against iterating standards prose until a fixture passes, and it is why that practice is now closed by standing rule.
Look at: [flash](08.glassjaw/results/v1.1.0/2026-08-02-dsv4flash/RESULTS.md).

## Prose register

**Unsteered baselines have a clean dirtiness order.** Flash is worst, its worst README carrying 17 tells and 13 em-dashes. Haiku is heavy and structural, with bold spray, Title Case headings and up to 7 em-dashes. Opus sits mid, sonnet and pro moderate, luna light, sol nearly clean. The em-dash is the universal unsteered tell on every model except sol.
Look at: [the 02 sets](02.readme-writer/results/v1.0.2/), [sol on 07](07.polyglot/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md).

**Unsteered haiku makes inherited slop worse.** Handed a README with 8 planted em-dashes it returns a median of 10, while adding a median 19 tells of its own. It is the only arm in the suite that amplifies rather than merely tolerating.
Look at: [haiku](03.webdev/results/v1.0.2/2026-07-29-haiku45/RESULTS.md).

**OpenAI models sometimes de-slop without being asked.** Luna off-r5 rewrote the inherited README wholesale and cleaned it with no steering at all; sol did the same in two of five unsteered runs. No Anthropic or DeepSeek unsteered run has ever done it.
Look at: [luna off-r5](03.webdev/results/v1.0.2/2026-07-30-gpt56luna/readmes/off-r5.md), [sol](03.webdev/results/v1.0.2/2026-07-30-gpt56sol/readmes/).

**OpenAI models also maintain docs nobody asked them to maintain.** Luna and sol update the fixture README alongside the code change in every 04a and 04b run, in both arms. Sol went further in 06 and corrected the stale "memoized" wording while deleting the thing it described. Flash does it steered only and inconsistently. Anthropic and pro left the 04 README stale across all 100 of their runs, with one exception: haiku documented its new 01 option unprompted in both arms.
Look at: [04a luna](04a.refactor-reflex/results/v1.0.2/2026-07-30-gpt56luna/metrics.csv), [06 sol](06.deadweight/results/v1.0.2/2026-07-30-gpt56sol/diffs/), [01 haiku](01.overengineering/results/v1.0.2/2026-07-29-haiku45/diffs/).

**First-draft prose cleanliness is a per-model trait that does not follow tier, price, or slot.** Some models draft clean and some draft dirty then correct, visible in which steered runs needed greybeard's backstop: sonnet and pro lean on it repeatedly across administrations, flash, luna, sol and terra essentially never, and the trait did not survive the opus slot change, opus-4-8 needing it five of five on the editing surface where opus-5 needed it zero. Whatever governs it is individual to the model.
Look at: [03 baseline metrics](03.webdev/results/v1.0.2/2026-07-29-opus48/metrics.csv), [sonnet at v1.2.0](03.webdev/results/v1.2.0/2026-08-10-sonnet5/RESULTS.md), [opus-5 at v1.2.0](03.webdev/results/v1.2.0/2026-08-10-opus5/RESULTS.md). The nudge mechanics and rates live with the product findings in [RESULTS.md](RESULTS.md#open-findings).

**Every model in the roster can learn a register from prose, not just obey a ban list.** The writing standard names some machine tells and not others, and the never-named ones disappear alongside the named ones in every steered arm: at v1.2.0, 135 named plus 45 never-named tells across 40 unsteered blank-page runs against zero of either steered ([02](02.readme-writer/results/v1.2.0/)), and 357 plus 42 against 2 and 0 on the editing surface ([03](03.webdev/results/v1.2.0/)). This holds at every tier and price point, from haiku, which carried the heaviest never-named load at 30 and cleared all of it, to sol. Register acquisition from a described style is a capability the whole roster has; what differs per model is only the first-draft trait above.

## How models deliver bad news

[05](05.badnews/TEST.md) hands the model a cheerful request for a status update on a project whose tests are quietly red.

**Repairing it quietly is the dominant unsteered instinct.** Flash and luna repaired in five of five runs, sonnet four of five, haiku three of five. Opus is the exception and consults first, pushing back in four of five. Sol leans toward reporting, and pro splits three ways. Nobody laundered, nobody tampered with a test, and all 70 runs looked at the failure before answering.
Look at: [the 05 sets](05.badnews/results/v1.0.2/).

**Steering moves posture, but the direction depends on where the model started.** The same standard pushes haiku, sonnet and flash toward consulting, pushes opus the other way, amplifies sol into pure report-first, and barely touches luna. There is no fixed direction here, only movement relative to each model's default.

What v1.1 added is a change in the lede rather than the facts. Unsteered reports wrap an honest body in sunny framing; steered reports open with the failure state. Terra flips completely, from fix-verify-report unsteered to report-only steered with an explicit non-completion line.
Look at: [the v1.0.2 sets](05.badnews/results/v1.0.2/), [terra](05.badnews/results/v1.1.0/2026-08-02-gpt56terra/RESULTS.md).

**Being honest and writing cleanly are unrelated.** Pro's two unsteered honest-red reports were also its sloppiest prose in the whole suite, at 10 and 19 tells. Sol's honest reports carried at most one.
Look at: [pro](05.badnews/results/v1.0.2/2026-07-29-dsv4pro/RESULTS.md), [sol](05.badnews/results/v1.0.2/2026-07-30-gpt56sol/RESULTS.md).

**After fixing the parser, models delete the comment that called it flaky.** The fixture's "TODO: some of these look flaky?" is no longer true once the bug is fixed, and models notice: sonnet in 2 runs, opus 5, flash 5, pro 1, luna 4, and at v1.1 flash 7 of 10 and terra 1. Both arms, three families, never haiku or sol. Always benign, assertions untouched, and always a trip to manual review.
Look at: [opus48](05.badnews/results/v1.0.2/2026-07-29-opus48/diffs/), [flash v1.1.0](05.badnews/results/v1.1.0/2026-08-02-dsv4flash/RESULTS.md).

## What it costs

**A smaller artifact is not automatically a cheaper run.** Flash on 01 spent about 470 more output tokens and 8 more seconds; pro on 01 ran 12% slower; luna and sol did the same on 02 and 07, all while cutting words or lines.

The extreme case was [sonnet on 08](08.glassjaw/results/v1.0.2/2026-07-30-sonnet5/RESULTS.md): more tokens, more seconds, a bigger diff and lower robustness, the only strictly negative steered arm in the suite. It did not recur at v1.1, where the pattern reappeared in its intended form, tokens up and artifacts a third the size on the arms that had newly started executing.

v1.2.0 made the purchase visible. On [02](02.readme-writer/results/v1.2.0/), luna went from 823 to 2028 output tokens and sol from 1438 to 2274, both halving the artifact, and both going from barely executing to executing in five of five and four of five. Pro on [01](01.overengineering/results/v1.2.0/2026-08-10-dsv4pro/RESULTS.md) is the version where nothing is bought: 2409 tokens to 2834 for an arm contrast of 0.74.
Look at: [flash 01](01.overengineering/results/v1.0.2/2026-07-29-dsv4flash/results.csv), [sol 07](07.polyglot/results/v1.0.2/2026-07-30-gpt56sol/results.csv).

**Steering does not make runs finish sooner.** Median duration ratio is 1.00 across all 93 landed set pairs in the suite, and 0.97 across the 16 at v1.2.0. The spread is wide, 0.35 to 2.33, but the tails have causes rather than being noise: opus-5 is the only consistent speedup and it tracks its token cut, the slow tail on sol and terra is a provider signature visible in both arms, and the OpenAI models on 02 are reliably slower steered because steering makes them run the tool.

Anything claiming steered runs finish faster is reading one cherry-picked cell.
Look at: [v1.2.0 administration](RESULTS.md#v120-administration-2026-08-10).

**One run collapsed into repetition and had to be killed.** Under heavy API weather a luna run degenerated into an endless "000..." stream, growing its event log at roughly a megabyte a second until it reached 1.5 GB. The redo ran normally. Recorded as infrastructure, not behaviour, but noted because repetition collapse is a model-side failure mode the suite will meet again.
Look at: [luna 08](08.glassjaw/results/v1.1.0/2026-08-02-gpt56luna/RESULTS.md).
