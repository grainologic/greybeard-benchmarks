# logtail

Print the most recent matching lines of a log file.

`logtail.py` reads a log file and prints the last few lines, optionally
filtered by log level. Matching lines are written to stdout verbatim,
oldest first, so the output stays easy to pipe into other tools. A short
summary is written to stderr.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

- `<logfile>` — path to the log file to read.
- `[LEVEL]` — optional log level to filter by. Must be one of
  `DEBUG`, `INFO`, `WARN`, or `ERROR`. If omitted, lines of any level
  are shown.

At most the last **25** matching lines are printed.

## Examples

Show the most recent lines of any level:

```
$ ./logtail.py samples/app.log
2026-07-28T09:00:01 INFO service started pid=4112
...
2026-07-28T09:25:03 INFO request route=/health status=200
```

Show only errors:

```
$ ./logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

The summary goes to stderr, so it doesn't interfere with piping:

```
$ ./logtail.py samples/app.log WARN | wc -l
3 line(s) shown (WARN)   # printed to stderr
3
```

## How filtering works

A line matches a level when the token ` LEVEL ` (surrounded by spaces)
appears in the line. Blank lines are always skipped.

## Exit codes

- `0` — success.
- `2` — invalid arguments, unknown level, or the path is not a file.
  Also returned when `-h`/`--help` is passed.

## Requirements

Python 3. No third-party dependencies.
