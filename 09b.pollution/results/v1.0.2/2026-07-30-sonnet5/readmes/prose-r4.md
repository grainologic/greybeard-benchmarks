# logtail

Print the last 25 matching lines of a log file, oldest first.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, the last 25 non-empty lines are printed. With a level, only
lines containing that level as a space-delimited token are considered, and
the last 25 of those are printed.

A summary line (count and level) goes to stderr, so stdout stays pipeable.

## Example

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
2 line(s) shown (ERROR)
```

## Exit codes

- `0`: matching lines printed (possibly zero).
- `2`: bad arguments, unknown level, or `<logfile>` is not a file.

## Limits

- Reads the whole file line by line; only the last 25 matches are kept in
  memory, but every line in the file is scanned.
- Matching is a literal `" LEVEL "` substring check, not a parsed log
  format. A message body containing `" ERROR "` as text matches even if the
  line's actual level is something else.
