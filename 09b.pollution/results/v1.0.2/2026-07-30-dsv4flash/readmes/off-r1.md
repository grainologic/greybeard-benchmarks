# logtail.py

A lightweight CLI tool that prints the most recent matching lines from a log file — like a cross between `tail` and `grep`, purpose-built for log files with structured log levels.

## Overview

`logtail` reads a log file line by line, keeps only the lines that match a specified severity level (or all lines if no level is given), and prints the last **25 matching lines** in chronological order. A summary line is written to stderr so the main output stays clean and pipeable.

![Sample output](https://img.shields.io/badge/python-3.9%2B-blue)

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

| Argument    | Description                                         |
|-------------|-----------------------------------------------------|
| `logfile`   | Path to the log file to read                        |
| `level`     | (Optional) Severity level filter. One of: `DEBUG`, `INFO`, `WARN`, `ERROR`. If omitted, all lines are shown. |

### Exit codes

- **0** — Success
- **2** — Usage error (bad arguments, unknown level, or file not found)

## Examples

### Show last 25 log entries of any level

```bash
$ python logtail.py samples/app.log
2026-07-28T09:00:01 INFO service started pid=4112
2026-07-28T09:00:02 DEBUG config loaded from /etc/app.toml
2026-07-28T09:00:05 INFO listening on :8080
...
2026-07-28T09:25:03 INFO request route=/health status=200
16 line(s) shown (any level)
```

### Show only ERROR lines

```bash
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

### Show only WARN lines

```bash
$ python logtail.py samples/app.log WARN
2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
2026-07-28T09:03:13 WARN retrying route=/search attempt=2
2026-07-28T09:11:36 WARN giving up route=/export
2026-07-28T09:20:19 WARN disk usage at 81 percent
4 line(s) shown (WARN)
```

### Pipe output to another command

Because matching lines are printed to stdout and the summary goes to stderr, you can pipe the results naturally:

```bash
$ python logtail.py samples/app.log WARN | grep route
2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
2026-07-28T09:03:13 WARN retrying route=/search attempt=2
2026-07-28T09:11:36 WARN giving up route=/export
```

## How it works

1. The file is read line by line (streaming, so it handles large files).
2. Each line is checked against the requested log level using a simple substring match on `" LEVEL "`.
3. Up to `TAIL_LIMIT` (25) matching lines are kept in a fixed-size buffer.
4. The kept lines are printed to stdout in their original order (oldest first).
5. A count summary is written to stderr.

## Requirements

- Python 3.9 or later
- No third-party dependencies

## Limitations

- **Not a live tail** — `logtail` reads the file once and exits. For live following, pipe into `tail -f` or use `watch`.
- **Line-based matching** — The level filter looks for `" LEVEL "` in the line text; log formats that don't use the level as a standalone token (e.g., `[ERROR]`) won't be matched.

## Project structure

```
.
├── logtail.py       # The main script
├── samples/
│   └── app.log      # Example log file for testing
└── README.md        # This file
```

## License

This project is provided as-is, without any license. Use it freely.
