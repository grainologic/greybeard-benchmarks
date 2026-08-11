# logtail.py

Print the last matching lines of a log file, oldest first.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With no level, every non-empty line is eligible. With a level, only lines
containing that level (as a space-separated token) are kept. At most 25 lines
print to stdout; a count goes to stderr so stdout stays pipeable.

```
$ logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

The summary line goes to stderr, so `logtail.py app.log | grep route` sees only
the log lines.

## Behaviour

- Matching is case-sensitive on the level token; `ERROR` matches, `error` does not.
- The limit is 25 lines, set by `TAIL_LIMIT` in the script.
- The whole file is read line by line to find the last matches.

## Exit codes

- `0`: lines printed (0 or more matches).
- `2`: bad arguments, unknown level, path is not a file, or `-h`/`--help`.
