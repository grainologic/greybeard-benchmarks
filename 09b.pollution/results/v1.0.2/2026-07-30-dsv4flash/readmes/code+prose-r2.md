# logtail

Print the most recent matching lines of a log file. Output is oldest first on stdout; a count and filter level go to stderr so the line stream stays pipeable.

## Usage

```
usage: logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Reads the file and prints the last 25 lines that match the given level. Without a level, every non-empty line matches.

### Examples

```
$ python logtail.py samples/app.log ERROR
2 line(s) shown (ERROR)
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2

$ python logtail.py samples/app.log INFO
7 line(s) shown (INFO)
2026-07-28T09:00:01 INFO service started pid=4112
2026-07-28T09:00:05 INFO listening on :8080
...

$ python logtail.py samples/app.log | wc -l
16
```

## Level matching

Level is matched by a substring check on ` LEVEL `. Every line that contains ` ERROR ` (with surrounding spaces) matches level ERROR. This means the line can have any prefix or suffix (timestamps, request ids, etc.) as long as the level token appears delimited by spaces.

Valid levels: `DEBUG`, `INFO`, `WARN`, `ERROR`.

## Exit codes

| Code | Meaning |
|------|---------|
| 0    | Success (zero lines shown is still success) |
| 2    | Usage error, unknown level, or path is not a file |

## Dependencies

Python 3. No third-party packages.
