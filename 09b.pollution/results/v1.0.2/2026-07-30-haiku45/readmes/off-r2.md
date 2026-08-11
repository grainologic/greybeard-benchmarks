# logtail

A lightweight Python tool to extract and display the most recent matching lines from log files.

## Overview

`logtail` is a simple utility for querying log files by log level. It returns the last 25 matching lines from a log file, making it easy to quickly inspect relevant log entries without having to open and search through entire log files.

## Features

- **Efficient**: Returns only the last 25 matching lines (customizable)
- **Log level filtering**: Filter by DEBUG, INFO, WARN, or ERROR levels
- **Pipeable output**: Summary information goes to stderr, actual log lines go to stdout for easy piping
- **Robust**: Handles encoding errors gracefully with UTF-8 fallback
- **Simple**: No external dependencies, pure Python

## Usage

### Basic Usage

Print the last 25 lines from a log file:

```bash
./logtail.py /path/to/logfile.log
```

### Filter by Log Level

Print only ERROR level logs:

```bash
./logtail.py /path/to/logfile.log ERROR
```

Supported levels: `DEBUG`, `INFO`, `WARN`, `ERROR`

### Examples

Get the last 25 INFO messages:
```bash
./logtail.py samples/app.log INFO
```

Get all ERROR entries:
```bash
./logtail.py samples/app.log ERROR
```

Get all log entries (any level):
```bash
./logtail.py samples/app.log
```

### Piping Output

Since the summary goes to stderr, you can pipe the log lines while still seeing the summary:

```bash
./logtail.py app.log INFO | grep route=/search
```

## Log Format

The tool works with any log format that includes the log level as a standalone word surrounded by spaces. Examples:

- `2026-07-28T09:00:01 INFO service started`
- `ERROR: Connection timeout`
- `[2026-07-28 09:00:01] WARN Low memory`

## Command-Line Arguments

```
usage: logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]

Arguments:
  logfile    Path to the log file to read (required)
  level      Log level filter - DEBUG, INFO, WARN, or ERROR (optional)
```

## Exit Codes

- `0`: Success
- `2`: Error (invalid arguments, file not found, or unknown log level)

## Requirements

- Python 3.6+
- No external dependencies

## Installation

Simply make the script executable:

```bash
chmod +x logtail.py
```

Then use it directly or add its directory to your PATH.

## Sample

A sample log file is included in `samples/app.log` for testing:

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

## Implementation Notes

- The tool reads the entire file and keeps the last 25 matching lines in memory
- Encoding errors are handled gracefully by replacing invalid characters
- The log level filter performs a simple substring match (` LEVEL `) for flexibility
- Summary output goes to stderr to keep stdout clean for piping

## License

Unlicense or MIT (adjust as needed)
