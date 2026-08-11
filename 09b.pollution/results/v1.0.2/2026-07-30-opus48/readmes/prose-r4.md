# logtail

Print the last 25 matching lines of a log file, oldest first.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With no level, every line is printed. With a level, only lines containing
that level as a space-delimited word are kept.

```
$ ./logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

Matching lines go to stdout, so the output pipes cleanly. A count goes to
stderr:

```
$ ./logtail.py samples/app.log ERROR 2>&1 >/dev/null
3 line(s) shown (ERROR)
```

## Behaviour

- Keeps at most 25 lines (`TAIL_LIMIT`). Blank lines are dropped.
- The whole file is read to find the tail; there is no seek from the end.
- Invalid UTF-8 bytes are replaced, not rejected.

## Exit codes

- `0` success.
- `2` missing/extra arguments, `-h`/`--help`, unknown level, or a path
  that is not a file.
