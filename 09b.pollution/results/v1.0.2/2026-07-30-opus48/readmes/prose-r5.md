# logtail

Print the last 25 matching lines of a log file, oldest first.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With a level, only lines containing that level (as a space-delimited word) are
kept. Without one, every non-empty line is eligible.

```
$ logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

The matching lines go to stdout verbatim, so the output pipes cleanly. A count
goes to stderr:

```
3 line(s) shown (ERROR)
```

## Limit

The line cap is 25, set by `TAIL_LIMIT` in `logtail.py`. Edit that constant to
change it.

## Exit codes

- `0` success
- `2` bad arguments, unknown level, or path that is not a file
