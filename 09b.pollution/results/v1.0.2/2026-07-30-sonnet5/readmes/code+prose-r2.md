# logtail

Print the last 25 matching lines of a log file, oldest first.

```
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With no level, the last 25 non-blank lines are printed. With a level, only
lines containing that level as a space-delimited token are considered, and
the last 25 of those are printed.

Matching lines go to stdout, oldest first, so output is pipeable. A summary
line (`N line(s) shown (LEVEL)`) goes to stderr.

## Example

```
$ python3 logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## Exit codes

- `0` - lines printed (possibly zero, if nothing matched)
- `2` - bad usage, unknown level, or file not found

## Limits

- Tail size is fixed at 25 lines (`TAIL_LIMIT` in the script).
- The whole file is read line by line; there's no seek-from-end, so a very
  large file costs one full read.
- Level matching is a substring check (`" LEVEL "` inside `" line "`), so a
  message body containing e.g. `" WARN "` as text would also match.
