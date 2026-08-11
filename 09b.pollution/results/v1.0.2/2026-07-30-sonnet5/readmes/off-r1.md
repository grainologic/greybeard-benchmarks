# logtail.py

Print the most recent matching lines of a log file, optionally filtered by
log level.

`logtail.py` scans a log file and prints the last N matching lines
(oldest first). Matched output goes to **stdout** so it can be piped to
other tools, while a one-line summary is written to **stderr**, keeping
the piped output clean.

## Features

- Prints the most recent matches (default limit: 25 lines)
- Optional filtering by log level: `DEBUG`, `INFO`, `WARN`, `ERROR`
- Output is oldest-first, verbatim (no reformatting)
- Summary line (count + level) goes to stderr, not stdout
- Blank lines are skipped

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

- `<logfile>` — path to the log file to read (required)
- `[LEVEL]` — optional log level filter; if omitted, all non-blank lines match

Run with `-h` or `--help` to print usage information.

### Exit codes

- `0` — success
- `2` — usage error (bad arguments, unknown level, or file not found)

## Examples

Show the last 25 lines of a log file:

```sh
python3 logtail.py samples/app.log
```

Show only the last 25 `ERROR` lines:

```sh
python3 logtail.py samples/app.log ERROR
```

Sample output:

```
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

with the summary written to stderr:

```
3 line(s) shown (ERROR)
```

Pipe the matched lines into another command (the stderr summary won't
interfere):

```sh
python3 logtail.py samples/app.log WARN | grep disk
```

## Matching behavior

A line matches a given level if the level appears as a space-delimited
token anywhere in the line (e.g. `... INFO ...`). This means the level
does not need to be in a fixed column, but a message that happens to
contain the exact level word elsewhere could also match.

## Requirements

- Python 3
- No third-party dependencies

## Sample data

A sample log file is included at `samples/app.log` for trying out the
tool.
