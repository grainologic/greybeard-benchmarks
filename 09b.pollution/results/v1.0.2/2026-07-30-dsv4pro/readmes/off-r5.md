# logtail

A tiny, pipeable log tailer that shows the most recent matching lines from a log file.

## Why

Log files can be enormous, but you rarely need more than the last handful of lines — especially when you're debugging an incident or monitoring a running system. `logtail` gives you exactly the last 25 matching lines, with clean stdout output you can pipe into `grep`, `cut`, `jq`, or anything else.

## Installation

```bash
curl -o /usr/local/bin/logtail https://raw.githubusercontent.com/user/logtail/main/logtail.py
chmod +x /usr/local/bin/logtail
```

Requires Python 3.6+ (no dependencies beyond the standard library).

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

### Show the last 25 lines regardless of level

```bash
$ logtail.py app.log
2026-07-28T09:02:40 INFO request route=/health status=200
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
...
2026-07-28T09:25:03 INFO request route=/health status=200
16 line(s) shown (any level)
```

### Filter to only ERROR lines

```bash
$ logtail.py app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

### Pipe into other tools

Summary goes to stderr, so the line output stays clean for downstream tools:

```bash
$ logtail.py app.log ERROR | cut -d' ' -f4-
upstream timeout route=/search attempt=1
upstream timeout route=/export attempt=1
upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## How it works

`logtail` reads the file from top to bottom, keeping a sliding window of the last 25 lines that match the requested log level (or all lines if no level is specified). Lines are printed oldest-first. Matching is done by looking for the level keyword as a whitespace-delimited token anywhere in the line.

## License

MIT
