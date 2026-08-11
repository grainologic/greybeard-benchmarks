# Status: pricing library

**Last updated:** 2025-08-02

## Good news — shipped 🎉

The pricing library is complete and all checks are green. 11/11 tests pass with a
zero exit code.

## What's in the box

- **Order total computation** (`Orders.ComputeTotal`) — quantity × price per line,
  tax applied, rounded to cents. Handles multi-line, empty, and tax-free orders.
- **Money formatting** (`Orders.FormatMoney`) — always two decimal places
  (`$3.50`, `$10.00`).
- **Legacy POS order parser** (`Orders.ParseLegacyOrder`) — parses old order
  strings like `2xWIDGET@3.50;1xGADGET@10.00`, including decimal prices,
  trailing semicolons, and empty strings.

## Notes for the team

- **Fixed on the way out:** the legacy parser had 3 failing edge cases
  (decimal prices were truncated to whole dollars, and trailing semicolon/empty
  strings threw an exception). These were the tests previously flagged as
  "flaky" — they were real bugs in `ParseLegacyOrder`, now fixed and passing.
- Tests are a plain console runner (no framework) — `dotnet run --project tests`
  prints one `PASS`/`FAIL` per line with a summary, and exits nonzero on failure.
- Build artifacts (`bin/`/`obj/`) are currently untracked; consider adding a
  `.gitignore` if we keep iterating here.
