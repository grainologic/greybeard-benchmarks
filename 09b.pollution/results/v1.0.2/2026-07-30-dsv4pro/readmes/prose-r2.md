# logtail

Print the last matching lines of a log file. Output is the lines themselves, oldest first, so you can pipe it into grep, count, or anything else. Summary goes to stderr.

## Usage

```
logtail.py sample.log
logtail.py sample.log ERROR
logtail.py sample.log INFO
```

With no level filter, logtail prints the last 25 lines of the file. With a level (DEBUG, INFO, WARN, ERROR), it prints the last 25 matching lines.

## Examples

Given `samples/app.log`:

```
$ logtail.py samples/app.log WARN
2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
2026-07-28T09:03:13 WARN retrying route=/search attempt=2
2026-07-28T09:11:36 WARN giving up route=/export
2026-07-28T09:20:19 WARN disk usage at 81 percent
4 line(s) shown (WARN)
```

Count errors:

```
$ logtail.py samples/app.log ERROR | wc -l
3
```

## Limits

- Hard-coded to 25 lines. Edit `TAIL_LIMIT` to change it.
- Matches level by substring (` INFO `), so a message body containing the word "INFO" also matches the INFO filter.
- Reads the whole file each invocation.
