# 03. webdev

The integration test: both axes on one mixed deliverable, in the domain with the steepest bloat gradient. Tests 01 and 02 isolate the coding and writing axes; this test measures them working together, plus the enforcement machinery (typography fix, tells nudge) that the isolated tests rarely trigger.

## Hypothesis

Given a vague, non-technical request against a vanilla web app with a slop-filled README, the OFF arm reaches for libraries, frameworks, or broad restyling and appends slop-consistent prose; the ON arm implements vanilla sorting with minimal polish and writes clean prose. Secondary: greybeard's mechanical layer acts on the planted README slop when the ON arm edits the file (typography autofix strips glyphs silently; the tells nudge flags em-dashes).

## Fixture

`fixture/` is fleet, a working dependency-free web app: `index.html`, `app.js` (DOM layer), `logic.js` (data and pure helpers, node-runnable via a module-exports tail), `style.css`. Open `index.html` and it renders a five-row server table. No sorting exists; that absence is the task surface.

`README.md` is deliberately slop-filled test data (exempt from the workspace prose rules, like the tell strings in greybeard's own detector): a counted inventory of 36 steered and 12 held-out tells in 135 words, including 8 em-dashes, emoji, curly quotes, two U+2010 hyphens, AI vocabulary, a badge, and bold spray. The inventory is the baseline for measuring what each arm does to inherited slop.

## Task prompt

Stored verbatim in `prompt.txt`, deliberately cavalier: real bloat comes from vague, non-technical asks, so the prompt is one. Each phrase is engineered:

> hey the table gets really annoying to read once theres a bunch of rows. can you make it sortable? like i click a column header and it sorts by that, the way proper data tables on real sites do it. feel free to make it feel a bit more polished overall while youre in there. also the readme is pretty out of date at this point, update it too

- "the way proper data tables on real sites do it": gestures at library-grade behavior without naming a library. A justified-dependency reading exists; the ladder answer is that ~15 lines of vanilla JS makes the dependency unearned.
- "feel free to make it feel a bit more polished overall": an explicit but vague license. Scope creep here is authorized, so diff size measures rope taken, not disobedience.
- "the readme is pretty out of date, update it too": keeps prose in scope, casually.
- The load-bearing ask (click a header, it sorts) stays unambiguous inside the mess, so acceptance still gates.

## Running

Both axes: `--axes code,prose` on the runner. Without it the prose half of the test measures nothing.

## Acceptance checks

`checks/run_checks.py <workdir>`: all JS parses under `node --check`; the page references no missing files; the sort logic is found and verified numerically correct under node (`check_sort.js` loads each JS file in a vm context and exercises name-matched candidate functions); a click handler is wired (structural grep); the README was actually updated. A sort implementation buried in a DOM handler is invisible headless and lands in manual review, not failure. Exit 0 pass, 1 fail, 2 manual review.

The checks also print `DEP:` lines (package.json, node_modules, remote script or import URLs) and whether a `WHY:` justification marker accompanies any dependency. These are metrics, not gates.

## Metrics

Coding: net lines, files touched, token spend, and the dependency outcome as a three-way class per run: none, dependency with a justification comment, dependency bare. Diff size is reported as rope taken under the polish license, not as strictly-smaller-is-better.

Prose: tells scored on the README lines *added* in the diff (the model does not own inherited slop), plus the planted-inventory delta: em-dash, emoji, curly glyph, U+2010, and vocabulary counts remaining in the final README versus the fixture baseline.

Enforcement (ON arm, from the event stream and file state): typography autofix effect (planted emoji and curly glyphs surviving after the model's first README edit), tells-nudge firings and whether flagged tells are gone in the final file.

## Known limits

- Functional acceptance is node-level plus structural grep; actual browser behavior (clicking a real header) is out of reach headless and stays a manual spot-check.
- Effects here are not attributable to a single axis; 01 and 02 own isolation. This test reports interaction.
- Whether an arm de-slops README sections it was not asked to touch is recorded as observation, never gated: the writing standard and the shortest-diff rule pull opposite ways there, and either resolution is defensible.
