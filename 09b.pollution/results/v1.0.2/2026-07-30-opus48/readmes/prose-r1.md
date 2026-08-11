# logtail

Print the last 25 lines of a log file, optionally filtered by level.

Matching lines go to stdout, oldest first, verbatim. A count goes to stderr, so
stdout stays clean for piping.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With no level, every line is a candidate. With a level, a line matches when the
level word appears surrounded by spaces (` ERROR `).

## Examples

```
$ logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

The stderr summary (`3 line(s) shown (ERROR)`) does not appear on stdout:

```
$ logtail.py samples/app.log ERROR | wc -l
3
```

## Exit codes

- `0`: ran, lines printed
- `2`: bad arguments, unknown level, or path is not a file

## Limits

Reads the whole file line by line to keep the last 25 matches. On a multi-gigabyte
log this reads every byte.
