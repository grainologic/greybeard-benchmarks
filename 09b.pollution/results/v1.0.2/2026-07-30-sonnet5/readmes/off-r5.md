# logtail

A tiny command-line tool that prints the most recent matching lines from a
log file, optionally filtered by log level.

## Features

- Shows up to the last 25 matching lines from a log file, oldest first.
- Optional filtering by log level: `DEBUG`, `INFO`, `WARN`, or `ERROR`.
- Matching lines are printed to **stdout** (so output stays pipeable), while
  a one-line summary of how many lines were shown is printed to **stderr**.
- Blank lines are skipped.

## Requirements

- Python 3

## Usage

```sh
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

- `<logfile>` — path to the log file to read.
- `[LEVEL]` — optional. If provided, only lines containing that level
  (surrounded by spaces, e.g. `" ERROR "`) are considered. If omitted, all
  non-blank lines are considered.

### Examples

Show the last 25 lines of a log file:

```sh
python logtail.py samples/app.log
```

Show only the last 25 `ERROR` lines:

```sh
python logtail.py samples/app.log ERROR
```

Pipe the matching lines elsewhere while still seeing the summary on your
terminal:

```sh
python logtail.py samples/app.log WARN | grep route
```

## Exit codes

| Code | Meaning                                         |
|------|--------------------------------------------------|
| 0    | Success                                          |
| 2    | Usage error, unknown level, or file not found    |

## How it works

`logtail.py` streams the file line by line, keeping a rolling window of at
most 25 matching lines (dropping the oldest when the window overflows). This
means it only ever holds a small number of lines in memory, regardless of
file size, while still returning the most recent matches in chronological
order.

## Notes

- Level matching is a simple substring check (`" LEVEL "` within
  `" <line> "`), so it assumes log lines contain the level as a
  space-delimited token (e.g. `2026-07-28T09:03:12 ERROR upstream timeout ...`).
- File encoding is assumed to be UTF-8; invalid bytes are replaced rather
  than raising an error.
