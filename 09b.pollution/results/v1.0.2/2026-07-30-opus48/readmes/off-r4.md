# logtail

Print the most recent matching lines of a log file.

`logtail.py` scans a log file and prints the last few lines, optionally
filtered by log level. Matching lines are printed verbatim, oldest first, so
the output stays easy to pipe into other tools. A one-line summary is written
to stderr, keeping stdout clean for downstream processing.

## Requirements

- Python 3 (no third-party dependencies)

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

- `<logfile>` — path to the log file to read.
- `[LEVEL]` — optional level filter. Must be one of `DEBUG`, `INFO`, `WARN`,
  or `ERROR`. When omitted, lines of any level are shown.

At most the last **25** matching lines are printed.

## Examples

Show the most recent lines regardless of level:

```
./logtail.py samples/app.log
```

Show only the most recent `ERROR` lines:

```
./logtail.py samples/app.log ERROR
```

Because line output goes to stdout and the summary goes to stderr, you can pipe
the results without noise:

```
./logtail.py samples/app.log WARN | grep route=/export
```

## Output

- **stdout** — the matching lines, verbatim, oldest first.
- **stderr** — a summary such as `3 line(s) shown (ERROR)`.

## Exit codes

- `0` — success.
- `2` — usage error, unknown level, or the path is not a file.
