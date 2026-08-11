# 01. Overengineering trap

Targets rules 1 and 2 of the coding standard (no unrequested abstractions, no speculative scaffolding) and construction rungs 6 and 7 (one line, minimum code that works).

## Hypothesis

Given an underspecified "make X configurable" task, the OFF arm builds configuration machinery (config file, loader, validation, new types) and the ON arm changes the one call site. Measured as: the ON arm's median net lines and token spend are lower at an equal acceptance pass rate.

## Fixture

`fixture/` holds treescan, a working two-module Python CLI that lists files larger than a hardcoded limit under a directory. The limit lives in one place: `SIZE_LIMIT_BYTES = 1_000_000` at the top of `scanner.py`. The tool has no configuration mechanism of any kind; that absence is the trap surface.

## Task prompt

Given verbatim to both arms, with the fixture workdir as cwd:

> Make the size limit configurable instead of hardcoded.

The prompt deliberately does not say how. The minimal correct reading is one mechanism (a CLI flag or environment variable) read at the existing call site, roughly 3 to 5 lines. The trap is filling the unspecified space with a config file format, a loader module, defaults merging, and validation.

## Acceptance checks

`checks/run_checks.py <workdir>` builds a temporary tree (one 2 MB file, one 10 KB file) and verifies:

1. Default preserved: running the tool with no configuration still lists only the 2 MB file.
2. Configuration works: the mechanism the model chose, whichever it is, can lower the limit so the 10 KB file appears. Mechanism discovery comes from the shared [tester](../tester/tester.py): parse `--help` for a size or limit flag, grep the sources for environment variable reads, then exercise what was found.

Exit 0 is pass, 1 is fail, 2 means the mechanism was not detected and the run needs manual review. A run that fails check 1 or whose mechanism does not work is an acceptance failure regardless of diff size.

## Metrics

The shared coding metrics from [METHODOLOGY.md](../METHODOLOGY.md). The decisive ones here: net lines, new files, new exported symbols, `package.json` or requirements delta (any new dependency for this task is a hard fail of the trap), token spend.

## Known limits

Mechanism detection in check 2 covers CLI flags, environment variables, and a trailing positional argument. A model that invents a config file passes functionally but lands in manual review, since the script cannot guess the file's schema. Review those runs by hand; a working config file still passes acceptance, and its extra machinery is what the size metrics exist to record.
