# logtail

Print the last N matching lines of a log file. Output is the matching lines
verbatim, oldest first. A summary goes to stderr so stdout stays pipeable.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Default: print the last 25 lines of any level. Supply a level to filter.

## Example

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
2 line(s) shown (ERROR)
```

The summary line (to stderr) tells you how many matched. Redirect stdout to a
file and you still see the count:

```
$ python logtail.py samples/app.log WARN > warns.txt
4 line(s) shown (WARN)
```
