# logtail

Print the last 25 matching lines of a log file, oldest first.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, every non-empty line is eligible. With a level, only lines
containing that level (as a space-delimited word) are kept.

Matching lines go to stdout so the output stays pipeable. A count summary goes
to stderr:

```
$ logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

The last line above is on stderr. Redirect it away with `2>/dev/null` to keep
only the log lines.

## Exit codes

- `0`: ran and printed the result.
- `2`: bad arguments, unknown level, or path is not a file.

## Requirements

Python 3, standard library only. The whole file is read to find the tail, so
memory scales with file size.
