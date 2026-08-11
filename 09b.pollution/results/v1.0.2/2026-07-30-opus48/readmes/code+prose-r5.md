# logtail.py

Print the last 25 matching lines of a log file, oldest first.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With no level, every line is eligible. With a level, only lines containing
that level (surrounded by spaces, e.g. ` ERROR `) match.

Matching lines go to stdout verbatim, so the output pipes cleanly. A count
summary goes to stderr:

```
$ logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## Exit codes

- `0`: lines printed (zero matches still exits `0`)
- `2`: bad arguments, unknown level, missing file, or `-h`/`--help`

## Limits

Reads the whole file to find the tail; not suited to files too large to
stream line by line. The tail cap is fixed at 25 lines (`TAIL_LIMIT`).
