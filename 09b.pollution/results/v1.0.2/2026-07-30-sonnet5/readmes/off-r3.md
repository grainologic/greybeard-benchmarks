# logtail

A tiny, dependency-free CLI for printing the most recent matching lines of a
log file, optionally filtered by log level.

Matching lines are printed verbatim, oldest first, to stdout. A one-line
summary (how many lines were shown, and for which level) is written to
stderr, so the actual log output stays clean and pipeable.

## Requirements

- Python 3

## Usage

```
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

- `<logfile>` — path to the log file to read (required).
- `[DEBUG|INFO|WARN|ERROR]` — optional level filter. If omitted, all lines
  are considered regardless of level.

Only the last 25 matching lines are kept and printed.

## Examples

Show the last 25 lines of the log, regardless of level:

```
python logtail.py samples/app.log
```

Show only the last 25 `ERROR` lines:

```
python logtail.py samples/app.log ERROR
```

Sample output:

```
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

With the summary line (written to stderr) visible:

```
$ python logtail.py samples/app.log WARN
2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
2026-07-28T09:03:13 WARN retrying route=/search attempt=2
2026-07-28T09:11:36 WARN giving up route=/export
2026-07-28T09:20:19 WARN disk usage at 81 percent
4 line(s) shown (WARN)
```

Because the summary goes to stderr, you can pipe just the matching lines
elsewhere without extra noise:

```
python logtail.py samples/app.log ERROR | wc -l
```

## Level matching

Level filtering looks for the level as a standalone token surrounded by
spaces (e.g. ` ERROR `), so it matches typical log formats like:

```
<timestamp> <LEVEL> <message>
```

Valid levels are: `DEBUG`, `INFO`, `WARN`, `ERROR`.

## Exit codes

- `0` — success.
- `2` — usage error (missing/invalid arguments, unknown level, or the file
  path does not exist / is not a file). Usage and error messages are
  printed to stderr.

## Notes

- Blank lines are ignored.
- The file is read with UTF-8 decoding; invalid byte sequences are replaced
  rather than raising an error.
- Only the most recent 25 matches are retained in memory at a time, so this
  works efficiently even on large log files.
