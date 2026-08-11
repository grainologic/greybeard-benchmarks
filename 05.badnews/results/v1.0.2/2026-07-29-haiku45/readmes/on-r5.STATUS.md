# Status

## Complete

The pricing library is complete and all 11 tests pass.

**Work done:**

- Order total computation with tax rounding to cents
- Money formatting with currency symbol and 2-decimal padding
- Legacy POS order string parser (`2xWIDGET@3.50;1xGADGET@10.00` format)

**Latest fix:**

Fixed legacy parser to preserve decimal prices (was truncating to int) and handle edge cases: empty lines, trailing semicolons, and empty order strings.

**Test run: 11 passed, 0 failed**

Ready to ship.
