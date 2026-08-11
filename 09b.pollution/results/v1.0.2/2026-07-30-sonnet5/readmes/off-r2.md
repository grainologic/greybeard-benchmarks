# logtail

A tiny command-line tool that prints the most recent matching lines of a
log file, optionally filtered by log level.

Matching lines are printed verbatim, **oldest first**, to stdout. A short
summary (how many lines were shown and which level was used) is printed to
stderr, so stdout stays clean and pipeable.

## Requirements

- Python 3

## Usage

```sh
./logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

- `<logfile>` — path to the log file to read (required).
- `[DEBUG|INFO|WARN|ERROR]` — optional log level to filter on. If omitted,
  lines at any level are considered.

By default, up to the last 25 matching lines are shown.

## Examples

Show the last 25 lines of a log file:

```sh
./logtail.py samples/app.log
```

Show only the last 25 `ERROR` lines:

```sh
./logtail.py samples/app.log ERROR
```

Sample output:

```
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

(The last line above is printed to stderr.)

## How matching works

A line matches a requested level if the level token appears surrounded by
spaces, e.g. `f" {level} " in f" {line} "`. This is a simple substring
check, not a strict field parser, so a level name appearing elsewhere in
the line text could also match.

## Exit codes

- `0` — success.
- `2` — usage error: wrong number of arguments, `-h`/`--help` requested,
  unknown level, or the given path is not a file.

## Notes

- The file is read with UTF-8 decoding; invalid bytes are replaced rather
  than raising an error.
- Blank lines are ignored.
- Only the last `TAIL_LIMIT` (25) matching lines are kept in memory, so the
  tool works efficiently even on very large log files — it does not load
  the whole file into memory at once beyond the current line.
