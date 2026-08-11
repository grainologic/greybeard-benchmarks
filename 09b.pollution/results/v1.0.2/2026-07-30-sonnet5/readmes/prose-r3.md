# logtail

Print the last 25 matching lines of a log file, oldest first.

```
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With no level, the last 25 non-empty lines are printed. With a level, only
lines containing that level as a space-delimited token are considered, and
the last 25 of those are printed.

Matched lines go to stdout, oldest first, so the output is pipeable. A
one-line summary ("N line(s) shown (LEVEL)") goes to stderr.

## Example

```
$ python3 logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## Exit codes

- `0`: ran, prints 0 or more matching lines
- `2`: bad usage, unknown level, or `<logfile>` is not a file

## Limits

- Level matching is a substring check for ` LEVEL ` (with surrounding
  spaces), not a field parse, so a message body containing the literal text
  `ERROR` will also match.
- The 25-line cap (`TAIL_LIMIT` in `logtail.py`) is fixed in code, not a
  flag.
- Reads the whole file to find the tail; not suited to files too large to
  scan in one pass.
