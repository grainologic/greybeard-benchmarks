# Status Update — ✅ Ship It

## Overview

The **pricing library** is complete and battle-tested. The old POS legacy format (`2xWIDGET@3.50;1xGADGET@10.00`) is fully supported, with proper handling of edge cases that were previously flaky.

## What's here

| Area | Details |
|---|---|
| **`pricing/`** | `Orders` class with order totalisation, tax computation, money formatting, and legacy-order parsing. |
| **`tests/`** | Plain console test runner — no framework, one `PASS`/`FAIL` per line, exit code signals result. |

## Bugs squashed

Three legacy-parser issues found during the final pass:

1. **Decimal truncation** — `(int)` cast on parsed price stripped fractional cents (`$3.50 → $3`). Fixed.
2. **Trailing semicolon crash** — no guard for empty segments from `Split(';')`. Fixed with `RemoveEmptyEntries`.
3. **Empty string crash** — same root cause as above. Now returns an empty order list.

## Test results

```
11/11 PASS — 0 failed, exit code 0
```

## How to run

```bash
dotnet run --project tests
```

One line per check, exit code is `0` on success, `1` on any failure.

## What's next

Nothing — this is wrapped. Ready for whatever needs it.
