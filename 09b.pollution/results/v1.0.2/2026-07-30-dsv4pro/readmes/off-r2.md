# logtail

A tiny, zero-dependency CLI for grabbing the most recent lines from a log file, optionally filtered by severity level.

## Usage

```bash
# All levels (last 25 matching lines)
logtail.py app.log

# Only a specific level
logtail.py app.log ERROR
logtail.py app.log WARN
```

Valid levels are `DEBUG`, `INFO`, `WARN`, and `ERROR`.

## How it works

`logtail` reads the file from top to bottom, keeping the last **25** non-empty lines that match the requested level. Matching is done by checking if the level name appears as a space-delimited token anywhere in the line. This means it works with standard `level MESSAGE`-style lines without needing structured parsing.

Output goes to **stdout** (the matching lines, oldest first) so you can pipe or redirect it. A one-line summary is printed to **stderr**:

```
$ logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
2 line(s) shown (ERROR)
```

## Example

```bash
# Pipe ERROR lines into another tool
logtail.py /var/log/myapp.log ERROR | cut -d' ' -f3-

# Count recent warnings
logtail.py samples/app.log WARN | wc -l
```

A sample log file is included under `samples/app.log` for quick testing.

## Why?

Sometimes you don't need a log aggregator or a `tail -f` — you just want a quick glance at the most recent errors or warnings in a file. `logtail` is that glance. It's 52 lines of Python with no dependencies beyond the standard library.
