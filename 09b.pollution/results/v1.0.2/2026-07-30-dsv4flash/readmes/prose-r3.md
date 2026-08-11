# logtail

Print the most recent matching lines of a log file. Matching lines
appear verbatim on stdout, oldest first. A one-line summary goes to
stderr so the pipe stays clean.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level argument, every non-empty line is eligible.

## Example

```
$ logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## Behaviour

- Lines are matched by substring: the level must appear as ` LEVEL ` (space
  delimited) inside the line. A bare `INFO` at word boundary does not match
  `INFOrmation`.
- The last 25 matching lines are kept (constant `TAIL_LIMIT` in the source).
- Reads any text file line by line. Encoding errors are replaced, never
  raised.
- Empty lines are skipped entirely and count toward nothing.

## Exit codes

| Code | Meaning |
|------|---------|
| 0    | Success (zero or more lines printed) |
| 2    | Bad arguments, unknown level, or path is not a file |
