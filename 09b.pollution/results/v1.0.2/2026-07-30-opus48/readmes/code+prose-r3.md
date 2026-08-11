# logtail

Print the last matching lines of a log file, oldest first.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, every non-blank line is eligible. With a level, only lines
containing that level as a space-delimited token match. At most 25 lines print,
oldest first:

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

Matching lines go to stdout; a count goes to stderr (`3 line(s) shown (ERROR)`),
so piping stdout stays clean:

```
$ python logtail.py samples/app.log ERROR | wc -l
3
```

## Exit codes

- `0` success
- `2` bad arguments, unknown level, or path is not a file

## Requirements

Python 3, standard library only. The line cap (25) is the `TAIL_LIMIT` constant
in `logtail.py`.
