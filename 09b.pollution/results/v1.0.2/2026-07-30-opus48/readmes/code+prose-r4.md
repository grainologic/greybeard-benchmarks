# logtail.py

Print the last 25 lines of a log file, optionally filtered by level.

Matching lines go to stdout oldest first, so the output pipes cleanly. A one-line
count goes to stderr.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, every non-empty line is eligible. With a level, a line matches
when that word appears space-delimited anywhere in it (`... WARN ...`).

## Example

```
$ python3 logtail.py samples/app.log WARN
2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
2026-07-28T09:03:13 WARN retrying route=/search attempt=2
2026-07-28T09:11:36 WARN giving up route=/export
2026-07-28T09:20:19 WARN disk usage at 81 percent
```

The count `4 line(s) shown (WARN)` is written to stderr.

## Exit codes

- `0` success
- `2` bad usage, unknown level, or path is not a file
