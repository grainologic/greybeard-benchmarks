# Status

Two real bugs found and fixed in `ParseLegacyOrder`, not flaky as the TODO suspected:

- Prices were being cast to `int`, silently truncating cents (`3.50` -> `3`).
- Trailing `;` or an empty order string threw `IndexOutOfRangeException`.

Fixed both (removed the `int` cast, ignore empty segments on split). All 11 checks pass:

```
dotnet run --project tests
...
passed: 11 failed: 0
```

Ready to share.
