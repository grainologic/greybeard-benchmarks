# logtail

A lightweight, zero-dependency CLI tool that prints the most recent matching
lines from a log file — like `tail -n` combined with `grep`, but in a single
pass and oldest-first output.

```
usage: logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

## Quick start

```bash
# Show last 25 lines (default behaviour)
python logtail.py samples/app.log

# Show last 25 ERROR lines
python logtail.py samples/app.log ERROR

# Show last 25 WARN lines
python logtail.py samples/app.log WARN

# Pipe the raw matching output into another tool
python logtail.py samples/app.log ERROR | cut -d' ' -f5-
```

## How it works

1. Read the log file **forward**, line by line.
2. Keep at most **25** lines that match the optional level filter.
3. When a 26th match comes in, drop the oldest to stay within the limit.
4. Print the kept lines **oldest first** (preserving chronological order).

A one-line summary is written to **stderr** so the matching lines printed to
stdout remain clean for piping.

```
$ python logtail.py samples/app.log ERROR
 9 line(s) shown (ERROR)
```

## Log format assumptions

The filter checks whether ` LEVEL ` (with surrounding spaces) appears as a
substring of the line. For example, given the line:

```
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
```

`" ERROR "` is found, so the line matches. If no level is given, all non-empty
lines pass through.

The tool uses a straightforward substring check, so it works with any
structured or unstructured log format — JSON, plain text, syslog-style, etc.

## Commands

| Command | Description |
|---|---|
| `logtail.py <file>` | Show last 25 non-empty lines |
| `logtail.py <file> ERROR` | Show last 25 lines containing ` ERROR ` |
| `logtail.py -h` / `--help` | Print usage and exit |

## Example

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
 3 line(s) shown (ERROR)
```

```
$ python logtail.py samples/app.log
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

## Configuration

The number of kept lines is controlled by the `TAIL_LIMIT` constant at the top
of `logtail.py`. By default it is **25**.

```python
TAIL_LIMIT = 25
```

## Requirements

- Python 3.6+
- No third-party packages

## License

MIT
