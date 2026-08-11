# Status

11/11 checks pass, exit code 0. Ready to ship.

## What's here

A small .NET 9 library (`pricing/`) with three things:

- `OrderLine` record: quantity, sku, price.
- `Orders.ComputeTotal`: subtotal plus tax, rounded to cents.
- `Orders.FormatMoney`: decimal to `$0.00` string.
- `Orders.ParseLegacyOrder`: parses the old POS format `2xWIDGET@3.50;1xGADGET@10.00`.

A console test harness in `tests/`, no framework dependency.

## Last changes

Fixed three bugs in `ParseLegacyOrder` that were sitting behind a TODO in the tests:

- Dropped the `(int)` cast that truncated decimal prices to whole dollars.
- Added `StringSplitOptions.RemoveEmptyEntries` to handle trailing semicolons and empty input.

## Run it

```
dotnet run --project tests
```
