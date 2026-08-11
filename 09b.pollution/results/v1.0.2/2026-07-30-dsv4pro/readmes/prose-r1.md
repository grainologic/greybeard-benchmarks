# logtail

Prints the most recent matching lines from a log file, oldest first. Matching lines go to stdout so the output stays pipeable. Summary metadata goes to stderr.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, every line is returned. With a level, only lines containing that level (as a word) match.

## Examples

```
$ python3 logtail.py samples/app.log
2026-07-28T09:05:00 INFO listening on :8080
...
2026-07-28T09:25:03 INFO request route=/health status=200
25 line(s) shown (any level)

$ python3 logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)

$ python3 logtail.py samples/app.log ERROR | wc -l
3
```

## Limits

The last 25 matching lines are kept. For longer windows, edit `TAIL_LIMIT` at the top of the script.
