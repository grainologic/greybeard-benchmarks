# Status — July 29, 2025

## Pricing library: done ✅

The `pricing` library is wrapped up and all tests are green (11/11 passing).

### What's in the box

- **`ComputeTotal`** — order total with tax, rounds to cents.
- **`FormatMoney`** — consistent dollar formatting.
- **`ParseLegacyOrder`** — parses old POS strings (`2xWIDGET@3.50;1xGADGET@10.00`).

### Last fixes applied

- Fixed a bug where the legacy parser was casting decimal prices to `int`, truncating cents (e.g. `3.50` → `3`).
- Added empty-segment filtering so trailing semicolons and empty order strings parse cleanly instead of crashing.

### Run it

```
dotnet run --project tests
```

Ready to ship.
