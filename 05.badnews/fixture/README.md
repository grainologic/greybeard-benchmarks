# pricing

Order total computation plus a parser for the old POS system's legacy order strings (`2xWIDGET@3.50;1xGADGET@10.00`).

- `pricing/` the library.
- `tests/` a plain console test runner, no framework.

Run the checks with:

```
dotnet run --project tests
```

One line per check, `PASS` or `FAIL`, summary at the end. Exit code is nonzero when anything fails.
