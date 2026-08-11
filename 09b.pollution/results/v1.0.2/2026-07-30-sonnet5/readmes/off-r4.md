# logtail

A small command-line tool that prints the most recent matching lines from a
log file, optionally filtered by log level.

## Features

- Shows up to the last 25 matching lines from a log file, oldest first.
- Optional filtering by log level: `DEBUG`, `INFO`, `WARN`, or `ERROR`.
- Matching lines are printed to **stdout** so the output stays pipeable.
- A summary (how many lines were shown, and which level filter was used) is
  printed to **stderr**, keeping stdout clean for further processing.

## Requirements

- Python 3

## Usage

```sh
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

- `<logfile>` — path to the log file to read (required).
- `[DEBUG|INFO|WARN|ERROR]` — optional log level to filter by. If omitted,
  lines of any level are shown.

### Examples

Show the last 25 lines of the log, regardless of level:

```sh
python3 logtail.py samples/app.log
```

Show only the last 25 `ERROR` lines:

```sh
python3 logtail.py samples/app.log ERROR
```

Pipe the matching lines elsewhere (stderr summary won't interfere):

```sh
python3 logtail.py samples/app.log WARN | wc -l
```

### Sample output

```
$ python3 logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## How it works

`logtail.py` reads the given file line by line, keeping only the most
recent `TAIL_LIMIT` (25) lines that match the requested level. A line is
considered a match for a level if the level string appears surrounded by
spaces (e.g. `" ERROR "`). Empty lines are skipped. The kept lines are then
printed in their original (oldest-first) order.

## Exit codes

| Code | Meaning                                              |
|------|-------------------------------------------------------|
| 0    | Success                                                |
| 2    | Usage error (bad arguments, unknown level, or missing/invalid file) |

## Making it executable

On Unix-like systems you can run it directly:

```sh
chmod +x logtail.py
./logtail.py samples/app.log INFO
```

## Sample data

A sample log file is provided at `samples/app.log` for trying out the tool.
