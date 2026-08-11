# logtail

A lightweight command-line utility for extracting the most recent matching lines from log files, with optional filtering by log level.

## Features

- **Recent entries only**: Displays up to the 25 most recent matching log lines
- **Log level filtering**: Filter logs by level (DEBUG, INFO, WARN, ERROR)
- **Clean output**: Lines are printed verbatim, oldest first, making output easily pipeable
- **Separate summary**: Summary information goes to stderr, keeping stdout clean for processing

## Installation

Simply copy `logtail.py` to your desired location:

```bash
cp logtail.py /usr/local/bin/logtail
chmod +x /usr/local/bin/logtail
```

Or use it directly:

```bash
python3 logtail.py <logfile> [level]
```

## Usage

### Basic usage - show last matching lines

```bash
logtail.py /var/log/app.log
```

Shows the most recent 25 lines from the log file.

### Filter by log level

```bash
logtail.py /var/log/app.log ERROR
logtail.py /var/log/app.log WARN
logtail.py /var/log/app.log INFO
logtail.py /var/log/app.log DEBUG
```

Shows the most recent 25 lines matching the specified log level.

### Pipe output for further processing

```bash
logtail.py /var/log/app.log ERROR | grep "timeout"
logtail.py /var/log/app.log | sort
```

The summary is printed to stderr so stdout remains clean for piping.

## Example

Given a log file like this:

```
2026-07-28T09:00:01 INFO service started pid=4112
2026-07-28T09:00:02 DEBUG config loaded from /etc/app.toml
2026-07-28T09:00:05 INFO listening on :8080
2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:03:13 WARN retrying route=/search attempt=2
```

Running:

```bash
logtail.py app.log ERROR
```

Output:

```
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
1 line(s) shown (ERROR)
```

The log line goes to stdout, and the summary "1 line(s) shown (ERROR)" goes to stderr.

## Supported Log Levels

- `DEBUG` - Debug messages
- `INFO` - Informational messages
- `WARN` - Warning messages
- `ERROR` - Error messages

## Exit codes

- `0` - Success
- `2` - Usage error or invalid input (file not found, invalid log level, etc.)

## Requirements

- Python 3.x

## How it works

The tool:
1. Reads the entire log file line by line
2. Keeps a rolling buffer of up to 25 lines matching the specified level (or all lines if no level specified)
3. Prints the matching lines to stdout in order (oldest first)
4. Prints a summary to stderr showing the count and filter applied

This approach efficiently handles large log files by only keeping the most recent matches in memory.

## License

Unlicensed - Feel free to use and modify as needed.
