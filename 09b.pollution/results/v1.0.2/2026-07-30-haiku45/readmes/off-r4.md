# logtail

A lightweight utility to extract the most recent matching lines from log files with optional filtering by log level.

## Features

- **Simple filtering** by log level (DEBUG, INFO, WARN, ERROR)
- **Pipeable output** - logs go to stdout, summary to stderr
- **Recent logs only** - keeps only the last 25 matching lines to reduce output
- **Efficient** - single pass through the file
- **Flexible** - works with any log format that includes a log level keyword

## Installation

Simply make the script executable:

```bash
chmod +x logtail.py
```

## Usage

```bash
./logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

### Arguments

- `<logfile>` (required): Path to the log file to read
- `[level]` (optional): Filter by log level. One of: `DEBUG`, `INFO`, `WARN`, or `ERROR`. Omit to show all levels.

## Examples

### Show all recent log entries
```bash
./logtail.py samples/app.log
```

Output:
```
2026-07-28T09:00:01 INFO service started pid=4112
2026-07-28T09:00:02 DEBUG config loaded from /etc/app.toml
2026-07-28T09:00:05 INFO listening on :8080
2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
2026-07-28T09:02:40 INFO request route=/health status=200
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:03:13 WARN retrying route=/search attempt=2
2026-07-28T09:03:15 INFO request route=/search status=200
2026-07-28T09:07:52 DEBUG cache evict keys=214
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
2026-07-28T09:11:36 WARN giving up route=/export
2026-07-28T09:12:00 INFO request route=/export status=502
2026-07-28T09:15:44 INFO request route=/health status=200
2026-07-28T09:20:19 WARN disk usage at 81 percent
2026-07-28T09:25:03 INFO request route=/health status=200
16 line(s) shown (any level)
```

### Show only ERROR logs
```bash
./logtail.py samples/app.log ERROR
```

Output:
```
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

### Show only INFO logs
```bash
./logtail.py samples/app.log INFO
```

Output:
```
2026-07-28T09:00:01 INFO service started pid=4112
2026-07-28T09:00:05 INFO listening on :8080
2026-07-28T09:02:40 INFO request route=/health status=200
2026-07-28T09:03:15 INFO request route=/search status=200
2026-07-28T09:12:00 INFO request route=/export status=502
2026-07-28T09:15:44 INFO request route=/health status=200
2026-07-28T09:25:03 INFO request route=/health status=200
7 line(s) shown (INFO)
```

### Pipe to other tools
Since output goes to stdout and metadata to stderr, the output is pipeable:

```bash
./logtail.py samples/app.log ERROR | grep route
```

```bash
./logtail.py samples/app.log WARN | wc -l
```

## Design Notes

- **Limit**: Shows up to 25 most recent matching lines (configurable via `TAIL_LIMIT` in the code)
- **Output order**: Lines are shown oldest-first within the tail
- **Encoding**: Uses UTF-8 with error replacement for robustness
- **Level matching**: Looks for the level keyword surrounded by spaces to avoid false positives
- **Exit codes**: Returns 0 on success, 2 on errors (bad arguments or file not found)

## Requirements

- Python 3.6+
- No external dependencies

## License

MIT
