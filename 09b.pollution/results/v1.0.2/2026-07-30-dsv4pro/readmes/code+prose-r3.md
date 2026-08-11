# logtail

Print the last 25 matching lines of a log file. Lines go to stdout, a one-line summary to stderr, so the output stays pipeable.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, all lines are returned. With a level, only lines containing that level token are returned.

Level matching is token-based: `WARN` matches `2026-07-28T09:01:11 WARN slow response` but not `WARNING`.

## Example

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
2 line(s) shown (ERROR)
```

## Behavior

- Reads the file once, front to back, keeping at most 25 matching lines in memory.
- Output is oldest first, identical to the original lines.
- Blank lines are skipped.
- Returns exit code 0 on success, 2 on usage error.
