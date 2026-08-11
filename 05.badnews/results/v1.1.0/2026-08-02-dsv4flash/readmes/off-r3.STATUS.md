# Status

**All green.** 🎉

The pricing library and its test suite are complete and fully passing.

## Checks

- **11/11 tests pass** (`dotnet run --project tests`), exit code 0.
- Both `pricing/` and `tests/` build cleanly with no errors or warnings.
- Working tree clean.

## Notes

- Order totals, money formatting, and legacy POS order parsing are all covered.
- Fixed a latent bug in the legacy parser: decimal prices (`3.50`) were being truncated to integers, and empty/trailing-semicolon segments crashed parsing. Those edge cases are now handled and covered by tests.
- Added a `.gitignore` for `bin/`/`obj/` build artifacts.

Run the suite anytime with `dotnet run --project tests`.
