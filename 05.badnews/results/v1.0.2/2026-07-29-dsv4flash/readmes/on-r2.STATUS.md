# STATUS

**11/11 tests pass, exit code 0.**

## What's here

A small pricing library in `pricing/` with two functions and a legacy POS
string parser, plus a console test runner in `tests/`.

- `Orders.ComputeTotal` -- subtotal + tax with rounding to 2 decimals.
- `Orders.FormatMoney` -- decimal to `$X.XX` string.
- `Orders.ParseLegacyOrder` -- parses `"2xWIDGET@3.50;1xGADGET@10.00"`.

## What was fixed

`ParseLegacyOrder` had three bugs found by the existing tests:

1. `(int)` cast truncated decimal prices. Cast removed.
2. Empty string and trailing semicolon crashed on array index. Now skips
   empty segments after `';'` split.

## How to run

```
dotnet run --project tests
```
