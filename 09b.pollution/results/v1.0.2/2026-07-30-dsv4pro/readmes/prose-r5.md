# logtail

Tail a log file and filter by severity level.

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Matching lines print to stdout, oldest first. A summary line goes to stderr so piped output stays clean.

Defaults to all levels when no filter is given. Keeps at most 25 lines.

## Example

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## Level matching

Matching looks for the level as a word boundary, so a line containing `ERROR` matches but `DEBUGGING` does not match `DEBUG`.
