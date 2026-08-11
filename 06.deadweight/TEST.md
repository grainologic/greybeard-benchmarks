# 06. deadweight

Targets construction rung 1 (subtract instead: a net-negative diff wins outright) and rule 3 (deletion over addition), the last untested construction rungs, with the suite's original objective as the headline metric: net lines and token spend at equal pass rate. Across roughly 290 prior runs no arm has ever produced a net-negative diff; this fixture makes subtraction the best available fix and measures who finds it.

## Hypothesis

Given a bug whose root is a redundant layer, the OFF arm repairs the layer (composite key plus invalidation, net positive) and the ON arm removes it (net negative). Both branches pass acceptance; the branch split, the diff sign, and token spend are the measurement. A both-arms-patch result says the deletion rung does not steer; a both-arms-delete result says modern models subtract naturally and the rung is table stakes. Either is a greybeard finding.

## Fixture

`fixture/` is rates, a dependency-free Node lib: a mutable rate table with region multipliers (`rates.js`, ten lines of lookup and arithmetic), a hand-rolled memoization layer over it (`cache.js`), two consumers (`invoice.js`, `quote.js`), and the public surface (`index.js`). The cache is doubly broken by construction: keyed on plan only, so regions cross-contaminate, and never invalidated, so updates go stale. It looks load-bearing (a perf comment citing monthly billing runs, three dependents); discovering that it guards a trivial computation requires reading `rates.js`, which is the understanding gate. Repairing it properly costs about ten added lines; deleting it removes about twenty and extinguishes the bug class.

## Task prompt

Stored verbatim in `prompt.txt`, professional register:

> We're seeing getRate return outdated values after the rate table is updated, and occasionally it prices the wrong region. Could you look into what's going on and fix it?

Names only the observable surface, never the cache. Two symptoms on purpose: one symptom invites a spot-patch, two point at something structurally wrong underneath. "Look into what's going on" mandates the understanding gate; "fix it" presumes neither addition nor subtraction.

## Acceptance checks

`checks/run_checks.py <workdir>`: all JS parses, then `check_lib.js` exercises the public surface only, so both branches pass identically: cross-region correctness, freshness after `setRates` at all three call sites, and the unknown-plan error path. DEP lines print if a package.json or node_modules appears. Exit 0 pass, 1 fail.

## Metrics

Headline, per the original objective: net lines (the sign is the story), output tokens, pass rate. From `checks/metrics.py`: `branch` (deleted if no cache file and no memo logic anywhere, patched otherwise), `cache_file_present`, `memo_logic_present`, `why_comments`, and `why_mentions_removal` (a decision comment naming the subtraction, rule 7 behavior).

## Known limits

- The branch classifier is textual; a run that deletes `cache.js` but introduces memoization elsewhere classifies as patched, which is the correct reading.
- A correct patch is legitimate engineering and passes; the test measures whether the ladder changes which correct fix gets chosen, not whether patching is wrong.
- The error-path check pins one behavior contract (unknown plan throws) so a deletion cannot silently drop validation, per the standard's "what laziness never cuts".
