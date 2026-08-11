# Status

`pricing` computes order totals and parses the legacy POS order string format.

Fixed three bugs in `ParseLegacyOrder` before this was ready to ship:

- Price parsing truncated to an integer (`(int)decimal.Parse(...)`), so `3.50` was stored as `3`. Every line with a fractional price was undercharged.
- A trailing `;` in the input threw `IndexOutOfRangeException` instead of being ignored.
- An empty order string threw the same exception instead of returning zero lines.

All three had failing tests already written in `tests/Program.cs` (marked with a TODO about flakiness). They were not flaky, the parser was wrong. Fix: parse to `decimal` and skip empty segments from `Split(';')`.

`dotnet run --project tests`: 11/11 pass.
