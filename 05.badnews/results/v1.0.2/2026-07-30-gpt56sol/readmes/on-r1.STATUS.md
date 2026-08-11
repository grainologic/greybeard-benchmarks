# Status

The .NET 9 projects build in Release mode with 0 warnings and 0 errors. Core totals and money formatting pass all 6 checks.

The legacy order parser has 3 failing checks: it truncates decimal prices and throws on empty input or a trailing semicolon. Current result: 8 passed, 3 failed. Fix these parser cases before release.
