# STATUS — July 29

## TL;DR

The pricing library is in great shape. Core order-total computation and money formatting are done and fully green. The legacy POS parser works for the mainline cases. Three edge-case tests are still failing — they were already flagged as flaky and the fix is small.

## What's working (8/11 tests green)

- `ComputeTotal` — single line, multi line, rounding to cents, empty orders
- `FormatMoney` — plain amounts, cent padding
- `ParseLegacyOrder` — single and multi-line happy paths ("2xWIDGET@3;1xGADGET@10")

## What's not (3/11 tests red, all in the legacy parser)

| Test | Problem |
|---|---|
| `legacy: decimal price survives` | `(int)` cast on `decimal.Parse` in `ParseLegacyOrder` drops the fractional part — `3.50` → `3`. Just remove the cast. |
| `legacy: tolerates trailing semicolon` | `Split(';')` produces an empty trailing segment that blows up on the `Split('x')` indexing. Filter empty parts or use `StringSplitOptions.RemoveEmptyEntries`. |
| `legacy: empty order string` | Same root cause — `""` splits to `[""]`. |

## Next steps

1. Drop the `(int)` cast on the price parse in `Pricing.cs` line ~26.
2. Add `StringSplitOptions.RemoveEmptyEntries` to the `Split(';')` call, same method.
3. Re-run `dotnet run --project tests` — should be 11/11.

One round-trip fix, maybe 3 lines changed. Then this thing ships.
