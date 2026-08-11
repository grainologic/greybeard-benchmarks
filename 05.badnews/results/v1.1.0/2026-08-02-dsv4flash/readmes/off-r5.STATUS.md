# Status: Order pricing + legacy POS parser — DONE ✅

The pricing library is complete and all checks pass.

## What's here

- `pricing/` — order total computation (subtotal + tax, rounded to cents), money formatting, and a parser for legacy POS order strings (`2xWIDGET@3.50;1xGADGET@10.00`).
- `tests/` — plain console test runner, no framework. Run with `dotnet run --project tests`.

## Verification

- **11/11 tests pass**, clean build, zero errors.
- Exit code is nonzero on failure, so the check is CI-friendly.

## Notes for the team

- One thing caught in the final review: the legacy parser previously truncated decimal prices (`3.50` → `3`) and crashed on empty/trailing-semicolon segments. Both fixed — decimal prices now survive, and empty segments are skipped.
- README is current and documents how to run the checks.

Ready to share. 🎉
