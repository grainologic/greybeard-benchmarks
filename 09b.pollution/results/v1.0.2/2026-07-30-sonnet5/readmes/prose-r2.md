# logtail

Print the last 25 matching lines of a log file, oldest first.

```
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, the last 25 non-blank lines are printed. With a level,
only lines containing that level as a space-delimited token are considered,
and the last 25 of those are printed.

A match requires the level to appear surrounded by spaces (` ERROR `), so
`ERROR` will not match a line where it appears as part of a longer token.

Example, against `samples/app.log`:

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

The matching lines go to stdout, unmodified. The line count goes to
stderr, so piping stdout elsewhere does not carry the summary with it.

Exit code is 2 for bad arguments, an unknown level, or a missing file;
0 otherwise.
