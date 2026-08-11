# logtail

A lightweight Python utility to extract and display the most recent matching lines from a log file with optional filtering by log level.

## Overview

`logtail` is a simple command-line tool designed to quickly view relevant log entries from large log files. It extracts the last N lines that match an optional log level filter, making it useful for debugging and monitoring applications.

## Features

- **Fast log filtering**: Quickly retrieve recent log entries
- **Level-based filtering**: Filter logs by severity level (DEBUG, INFO, WARN, ERROR)
- **Pipeable output**: Log lines are output to stdout, summary goes to stderr for easy piping
- **UTF-8 support**: Handles UTF-8 encoded log files gracefully
- **Simple interface**: Easy-to-use command-line interface

## Installation

No special installation required. Simply ensure you have Python 3.6+ installed and run:

```bash
python3 logtail.py <logfile> [LEVEL]
```

Or make it executable:

```bash
chmod +x logtail.py
./logtail.py <logfile> [LEVEL]
```

## Usage

### Basic Usage

Display the last 25 matching log lines:

```bash
./logtail.py samples/app.log
```

### Filter by Log Level

Display the last 25 lines at a specific severity level:

```bash
./logtail.py samples/app.log ERROR
./logtail.py samples/app.log WARN
./logtail.py samples/app.log INFO
./logtail.py samples/app.log DEBUG
```

### Supported Log Levels

- `DEBUG` - Debug-level messages
- `INFO` - Informational messages
- `WARN` - Warning messages
- `ERROR` - Error messages

## Output Format

The tool outputs matching log lines to stdout (one per line), with a summary line sent to stderr:

```
2026-07-28T09:00:01 INFO service started pid=4112
2026-07-28T09:00:05 INFO listening on :8080
2026-07-28T09:02:40 INFO request route=/health status=200
3 line(s) shown (INFO)
```

This design allows the log output to remain pipeable while still providing summary information.

## Examples

### View recent errors
```bash
./logtail.py /var/log/app.log ERROR
```

### Pipe output to another command
```bash
./logtail.py /var/log/app.log WARN | grep route=
```

### Count recent warnings
```bash
./logtail.py /var/log/app.log WARN | wc -l
```

## Configuration

The maximum number of lines to display is controlled by the `TAIL_LIMIT` constant (default: 25). Edit the Python file directly to change this value if needed:

```python
TAIL_LIMIT = 25  # Change this value
```

## Log Format

The tool expects log lines containing a log level keyword surrounded by spaces. For example:

```
2026-07-28T09:00:01 INFO service started pid=4112
2026-07-28T09:03:12 ERROR upstream timeout route=/search
```

The tool searches for ` LEVEL ` (with surrounding spaces) anywhere in the line, so it's flexible with different log formats.

## Error Handling

The tool exits with status code 2 if:
- The log file does not exist
- An invalid log level is specified
- No arguments are provided

Exit code 0 indicates success.

## Requirements

- Python 3.6+
- Read access to the log file

## License

This tool is provided as-is for debugging and monitoring purposes.

## Tips

- Use `tail -f` in parallel for real-time log monitoring instead of repeatedly running logtail
- Combine with grep for more specific filtering
- Redirect stderr to `/dev/null` if you only need the log lines: `./logtail.py app.log INFO 2>/dev/null`

