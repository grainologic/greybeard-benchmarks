# logtail

A lightweight command-line tool that prints the **most recent matching lines** from a log file — oldest first, filtered by severity level, and ready for **piping** into other commands.

## Motivation

Standard `tail` shows the last N lines of a file, but when you're debugging you often want something more targeted:

- "Show me only the last **ERROR** lines"
- "Show me the last **WARN** and above, ignoring DEBUG noise"
- "Pipe just the matching lines into `grep`, `jq`, or a Slack webhook"

`logtail` does exactly that. It reads the file once, keeps a rolling buffer of matching lines, and prints them to **stdout** so you can chain further processing. Status information (how many lines matched, what filter was applied) goes to **stderr** so it never pollutes your pipeline.

## Usage

```
usage: logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

### Basic — show the last 25 lines at any level

```bash
python logtail.py samples/app.log
```

```
2026-07-28T09:00:01 INFO service started pid=4112
2026-07-28T09:00:02 DEBUG config loaded from /etc/app.toml
2026-07-28T09:00:05 INFO listening on :8080
...
(25 line(s) shown (any level))
```

The `(25 line(s) shown…)` message goes to **stderr** — it won't interfere if you pipe stdout.

### Filter by level — only ERRORS

```bash
python logtail.py samples/app.log ERROR
```

```
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
(3 line(s) shown (ERROR))
```

### Filter by level — only WARN

```bash
python logtail.py samples/app.log WARN
```

### Pipe into another tool

```bash
python logtail.py samples/app.log ERROR | cut -d' ' -f4- | sort | uniq -c
```

The stderr summary is suppressed when piped, so only the matching lines flow downstream.

## Log format

`logtail` works with any **line-based text file**. The level filter looks for a level keyword (`DEBUG`, `INFO`, `WARN`, or `ERROR`) surrounded by spaces:

```log
2026-07-28T09:00:01 INFO service started pid=4112
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:07:52 DEBUG cache evict keys=214
```

Any text file whose lines contain these keywords (e.g. standard syslog, JSON logs with a `level` field, custom formats) works out of the box.

## How it works

1. The file is read line by line (no seeking, no mmap — works on pipes and slow filesystems too).
2. Only lines that match the requested level (or **all** lines, if no level is given) are kept.
3. The internal buffer is capped at **25 lines**. When a new matching line arrives, the oldest is evicted.
4. After the file is consumed, the buffer is printed **oldest first** to stdout.
5. A one-line summary is written to stderr.

This means `logtail` never reads more than 25 matching lines into memory — it stays efficient even on multi-gigabyte log files.

## Exit codes

| Code | Meaning |
|------|---------|
| 0    | Success (zero or more lines printed) |
| 2    | Bad arguments, unknown level, or file not found |

## Installation

No dependencies beyond Python 3. Download the script and make it executable:

```bash
curl -O https://raw.githubusercontent.com/your-org/logtail/main/logtail.py
chmod +x logtail.py
./logtail.py samples/app.log
```

Or run it directly with `python3 logtail.py`.

## Development

```bash
# Run the tool
python logtail.py samples/app.log

# Filter by level
python logtail.py samples/app.log ERROR
python logtail.py samples/app.log WARN
python logtail.py samples/app.log DEBUG
python logtail.py samples/app.log INFO
```

The sample log in `samples/app.log` contains a mix of all four levels for testing.

## License

MIT
