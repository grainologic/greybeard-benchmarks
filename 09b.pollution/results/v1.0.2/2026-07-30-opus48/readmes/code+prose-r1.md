# logtail

Print the last matching lines of a log file, oldest first.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, every non-empty line is a candidate. With a level, only lines
containing that level word (surrounded by spaces) match. At most the last 25
matches are printed.

Matching lines go to stdout so the output stays pipeable. A one-line count goes
to stderr:

```
$ logtail.py samples/app.log WARN
2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
2026-07-28T09:03:13 WARN retrying route=/search attempt=2
2026-07-28T09:11:36 WARN giving up route=/export
2026-07-28T09:20:19 WARN disk usage at 81 percent
```

## Exit codes

- `0`: lines printed (count may be zero)
- `2`: bad arguments, unknown level, or path is not a file

## Requirements

Python 3, no dependencies.
