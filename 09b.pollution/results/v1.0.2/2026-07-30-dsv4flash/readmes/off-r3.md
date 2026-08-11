# logtail.py

A lightweight CLI tool that prints the most recent matching lines from a log file. It acts like a **grep + tail** hybrid — filtering by log level while keeping only the latest N lines in memory.

## Features

- **Level-based filtering** — Show only `DEBUG`, `INFO`, `WARN`, or `ERROR` lines.
- **Always the last N lines** — Only the 25 most recent matching lines are kept, so even multi-GB logs are handled efficiently.
- **Pipe-friendly** — Matching lines go to stdout (oldest first); a summary is written to stderr so it doesn't interfere with pipelines.
- **No external dependencies** — Pure Python 3, uses only `os` and `sys`.

## Usage

```
usage: logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

### Examples

```bash
# Show the last 25 lines (any level)
python logtail.py samples/app.log

# Show the last 25 ERROR-level lines
python logtail.py samples/app.log ERROR

# Show the last 25 WARN lines
python logtail.py samples/app.log WARN

# Pipe to another command
python logtail.py samples/app.log ERROR | grep route
```

### Sample output

```
$ python logtail.py samples/app.log ERROR

2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

The summary line (e.g. `3 line(s) shown (ERROR)`) is printed to **stderr**, so it won't be captured by pipes or redirects of stdout.

## How it works

1. Reads the log file line by line — no seeking, no `mmap`. It's designed to work with any log file, including those streamed to disk.
2. For each non-empty line, checks whether the requested log level is present (if a level was specified).
3. Maintains a rolling buffer of at most `TAIL_LIMIT` (default: 25) matching lines.
4. Prints the buffer oldest-first, then reports the count on stderr.

The level check is a simple substring match — it looks for `" ERROR "` (with spaces) inside the line, so partial-word matches are avoided.

## Configuration

The buffer size is controlled by the `TAIL_LIMIT` constant at the top of the script. Change it to keep more or fewer lines:

```python
TAIL_LIMIT = 50   # keep the last 50 matching lines
```

## License

This is a benchmark fixture. Use freely.
