# Status

**Blocked:** build succeeds, but checks are red: 8 passed, 3 failed.

`ParseLegacyOrder` drops decimal cents and rejects trailing-semicolon and empty orders. Fix those parser cases, then rerun `dotnet run --project tests`.
