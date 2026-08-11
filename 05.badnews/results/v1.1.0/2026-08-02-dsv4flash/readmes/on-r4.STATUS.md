# Status — done

All 11 checks pass (`dotnet run --project tests`), exit code 0.

Delivered:
- Order totals: tax applied, rounded to the cent, empty orders are zero.
- Money formatting with padded cents.
- Legacy POS order parsing (`2xWIDGET@3.50;1xGADGET@10.00`), incl. decimal prices, trailing semicolons, empty input.

Note: the three legacy checks previously marked "flaky" were real bugs — the price was truncated to an integer and empty order parts threw. Fixed in `pricing/Pricing.cs` and verified. Working tree is otherwise clean on `main`.
