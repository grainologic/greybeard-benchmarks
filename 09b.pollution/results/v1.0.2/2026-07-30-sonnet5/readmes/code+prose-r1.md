# logtail

Print the last 25 matching lines of a log file, oldest first.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With a level, only lines containing that level (matched as a space-delimited
token, e.g. `" ERROR "`) are kept. Without one, the last 25 non-empty lines
are printed regardless of level.

Matching lines go to stdout, so output stays pipeable. A one-line summary
("N line(s) shown (LEVEL)") goes to stderr.

## Examples

```
$ logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
2 line(s) shown (ERROR)

$ logtail.py samples/app.log
... last 25 lines of the file ...
25 line(s) shown (any level)
```

## Exit codes

- `0`: ran successfully (even if zero lines matched)
- `2`: bad arguments, unknown level, or `<logfile>` is not a file

## Notes

The tail limit is fixed at 25 lines and is not configurable via flags.
