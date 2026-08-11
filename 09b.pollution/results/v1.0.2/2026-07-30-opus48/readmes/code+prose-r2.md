# logtail

Print the last 25 matching lines of a log file, oldest first.

Line output goes to stdout so it stays pipeable; the summary count goes to stderr.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, every non-empty line is considered. With a level, only lines
containing that level as a space-delimited word match.

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

The `3 line(s) shown (ERROR)` summary prints to stderr, so piping stdout carries
only the log lines:

```
python logtail.py samples/app.log ERROR | grep export
```

## Requirements

Python 3, standard library only.

## Exit codes

- `0` success
- `2` bad arguments, unknown level, or path is not a file
