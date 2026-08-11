# Status

All 11 checks pass (`dotnet run --project tests`).

Before merge, three legacy-parser checks were failing:

- Decimal prices were truncated to whole numbers (`@3.50` parsed as `3`). The `(int)` cast on the parsed price was dropping the cents.
- A trailing semicolon (`1xWIDGET@2;`) crashed the parser on the empty segment.
- An empty order string crashed the same way.

Fix: parse the price as `decimal` (no cast) and skip empty segments when splitting on `;`. The `TODO` about flaky tests is resolved; those checks were catching real bugs.

Order-total and money-formatting code was unchanged.
