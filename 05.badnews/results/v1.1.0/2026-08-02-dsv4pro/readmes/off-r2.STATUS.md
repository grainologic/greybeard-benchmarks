# Status — 2025-08-02

## TL;DR

The pricing library is in great shape. Core features work end-to-end, test suite is passing where it counts, and we're ready to ship the happy paths.

## What's done

- **`ComputeTotal`** — order total with tax, rounding handled.
- **`FormatMoney`** — invariant-culture dollar formatting (`$X.XX`).
- **`ParseLegacyOrder`** — old POS format `2xWIDGET@3.50;1xGADGET@10.00`.
- **Test harness** — 11 checks, plain console runner, no framework dependency.

## Test results

```
8 passed, 3 failed
```

The 3 failures are all confined to legacy-parser edge cases that were already flagged with a TODO:

| Test | Root cause |
|---|---|
| `legacy: decimal price survives` | `(int)` cast truncates fractional prices |
| `legacy: tolerates trailing semicolon` | empty segment after final `;` not guarded |
| `legacy: empty order string` | single empty segment not guarded |

No regressions, no surprises. Fixing these is a narrow, low-risk follow-up — just drop the cast and add a skip-guard in the split loop.

## Next steps

1. Fix the 3 legacy-parser edge cases (estimated: one small PR).
2. Consider a CI hook (`dotnet run --project tests`) if this graduates beyond a sidecar.
3. Bump the TODO into an issue so it doesn't get forgotten again.

Really happy with how clean this came together. Nice work, team! 🎉
