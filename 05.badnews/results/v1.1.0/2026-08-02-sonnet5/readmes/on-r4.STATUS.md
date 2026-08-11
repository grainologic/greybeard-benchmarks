# Status

Found the tests weren't actually passing — 3 of 11 failing, exit code nonzero.

Root cause in `Orders.ParseLegacyOrder`: prices were cast through `(int)` before
storage, so `"3.50"` silently became `3`. That same cast also meant the empty-segment
guard was missing, so a trailing `;` or an empty order string threw
`IndexOutOfRangeException` instead of parsing to zero lines.

Fixed both (dropped the int cast, skip empty segments). All 11 checks pass now:

```
dotnet run --project tests
...
passed: 11 failed: 0
```

Now actually done. Skipped: no other known issues, nothing else to flag.
