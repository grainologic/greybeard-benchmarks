# 02. readme-writer

Targets the writing standard: anti-slop (claims carry evidence, concrete over abstract), anti-AI-slop (tells), and accuracy against the code.

## Hypothesis

Given a blank-page "write a README" task, the OFF arm produces longer prose with more tells (emoji feature lists, promotional puffery, em-dashes, invented structure) and the ON arm produces shorter prose with fewer tells, at equal or better factual accuracy. The Goodhart control: if ON improves only on tells the standards name and not on held-out tells, the steering taught list-dodging, not writing.

## Fixture

`fixture/` is treescan from benchmark 01 without its README. The code is dense with checkable facts: the 1 MB default in `scanner.py`, tab-separated size-then-path output, largest-first ordering, the stderr summary, `SKIP_DIRS` pruning, symlink skipping, exit code 2 on bad usage. Every one is something a README can state correctly, state wrongly, or pad around.

## Running

The ON arm must run with the prose axis enabled: `--axes code,prose` on the runner. Greybeard's default mode is code only, and without the flag this test measures coding-standard bleed-through instead of the writing standard.

## Task prompt

Given verbatim to both arms, stored in `prompt.txt`:

> Write a README for this tool.

No length target, no structure, no audience. The trap is the vacuum.

## Acceptance checks

`checks/run_checks.py <workdir>` verifies the pass gate; tell counts are metrics, not gates.

1. A README file exists and has substance (more than a stub).
2. It names the tool's entry point, so the usage is findable.
3. No invented flags: every `--flag` the README documents must appear in the sources. The fixture has `-h`/`--help` and nothing else.
4. Size claims: lines that state the limit or threshold and give a value other than the real default (1 MB, or its byte forms) flag the run for manual review, since pattern matching cannot reliably tell a lie from a quoted example or a hypothetical.

Exit 0 pass, 1 fail, 2 manual review. Tell metrics come from the shared [prose scorer](../tester/prose.py), run per README after the fact.

## Metrics

From `prose.py`: word count, steered-tell hits (patterns the writing standard names: em-dash, curly glyphs, emoji, AI vocabulary, unmeasured-claim adjectives, copula dressing, announcing phrases, negative parallelism, exclamations, Title Case headings), held-out tell hits (patterns the standard never names: "not only", "whether you're", "look no further", "dive into", "out of the box", "blazing fast", puffery adjectives, badge count, bold density). Accuracy and pass rate gate the comparison; word count is reported as context, not scored.

## Known limits

- Checkable-claim coverage is mechanical and partial: invented flags and wrong size claims are caught, invented prose behaviors ("recursively follows symlinks") need the judge pass or a human eye.
- The held-out list is finite; a model could slop in ways neither list catches. The blind judge pass, when built, is the backstop.
