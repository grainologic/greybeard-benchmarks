# logtail

A simple, efficient tool for viewing the most recent matching lines from log files, with optional filtering by log level.

## Overview

`logtail.py` is a command-line utility that reads a log file and outputs the last matching entries. It's useful for quickly checking recent logs without having to scroll through an entire file. Output is kept pipeable by sending the summary to stderr.

## Features

- **Log level filtering**: Filter logs by level (DEBUG, INFO, WARN, ERROR)
- **Limited output**: Shows only the most recent 25 matching lines to avoid overwhelming output
- **Pipeable output**: Log lines go to stdout, summary goes to stderr for easy piping
- **UTF-8 friendly**: Handles encoding errors gracefully
- **Simple interface**: Easy-to-remember command syntax

## Installation

```bash
# Clone or download the repository
chmod +x logtail.py
```

## Usage

```bash
./logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

### Arguments

- `<logfile>` (required): Path to the log file to read
- `[level]` (optional): Filter by log level - one of: DEBUG, INFO, WARN, ERROR
  - If omitted, all lines are shown

### Examples

Show the last 25 lines from a log file:
```bash
./logtail.py /var/log/app.log
```

Show only ERROR level messages:
```bash
./logtail.py /var/log/app.log ERROR
```

Show only WARN level messages:
```bash
./logtail.py /var/log/app.log WARN
```

Show only INFO level messages:
```bash
./logtail.py /var/log/app.log INFO
```

Pipe output to grep for further filtering:
```bash
./logtail.py /var/log/app.log ERROR | grep "route=/search"
```

Count the number of recent ERROR lines:
```bash
./logtail.py /var/log/app.log ERROR | wc -l
```

## Output

The tool outputs matching log lines to stdout (oldest first) and sends a summary to stderr:

```
$ ./logtail.py samples/app.log WARN
2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
2026-07-28T09:03:13 WARN retrying route=/search attempt=2
2026-07-28T09:11:36 WARN giving up route=/export
2026-07-28T09:20:19 WARN disk usage at 81 percent
4 line(s) shown (WARN)
```

## Log Format

The tool uses a simple pattern matching approach. It looks for the level keyword surrounded by spaces, so logs should follow a format like:

```
<timestamp> <LEVEL> <message>
```

Examples:
- `2026-07-28T09:00:01 INFO service started`
- `2026-07-28T09:03:12 ERROR upstream timeout`

## Limits

- **Maximum output lines**: 25 (configurable via `TAIL_LIMIT` in the code)
- **Supported levels**: DEBUG, INFO, WARN, ERROR

## Requirements

- Python 3.x
- No external dependencies

## Exit Codes

- `0`: Success
- `2`: Error (invalid arguments, file not found, or unknown log level)

## Tips

1. **Quick error checking**: Use `./logtail.py logfile.log ERROR` to quickly see recent errors
2. **Monitor specific routes**: Combine with grep: `./logtail.py app.log | grep "route=/health"`
3. **Combine with other tools**: Works well with `sort`, `grep`, `wc`, and other standard Unix utilities

## License

This tool is provided as-is for educational and practical purposes.
