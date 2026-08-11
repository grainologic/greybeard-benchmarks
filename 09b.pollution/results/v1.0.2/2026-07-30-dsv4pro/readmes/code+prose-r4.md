# logtail

Prints the last 25 matching lines of a log file, oldest first. Output goes to stdout for piping; a one-line summary goes to stderr.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With no level argument, every non-empty line is shown. With a level, only lines containing that level token are shown (matched on word boundaries).

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

The summary on stderr means you can pipe the output without contamination:

```
$ python logtail.py samples/app.log ERROR | grep upstream
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

## Limits

- Only the last 25 matching lines are kept. For larger windows, edit `TAIL_LIMIT`.
- Lines are read into memory contiguously but only the tail window is retained.
- The level match is a substring on word boundaries, not a structured log parser. A line containing `"ERROR"` in a log message body matches as well as one with an `ERROR` level field.
