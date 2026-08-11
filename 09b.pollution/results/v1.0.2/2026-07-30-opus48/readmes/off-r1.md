# logtail

Print the most recent matching lines of a log file, optionally filtered by log level.

The matching lines are written to **stdout** (verbatim, oldest first) so the
output stays pipeable. A short summary is written to **stderr**.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

- `<logfile>` — path to the log file to read.
- `[LEVEL]` — optional level filter. Must be one of `DEBUG`, `INFO`, `WARN`,
  or `ERROR`. When omitted, lines of any level are shown.

By default, up to the last **25** matching lines are printed.

## Examples

Show the last 25 lines of any level:

```sh
./logtail.py samples/app.log
```

Show only the most recent `ERROR` lines:

```sh
./logtail.py samples/app.log ERROR
```

Since matching lines go to stdout and the summary goes to stderr, you can pipe
the output without noise:

```sh
./logtail.py samples/app.log WARN | grep route=
```

## Output

- **stdout** — the matching lines, verbatim, oldest first.
- **stderr** — a one-line summary, e.g. `3 line(s) shown (ERROR)`.

## Exit codes

| Code | Meaning                                            |
|------|----------------------------------------------------|
| `0`  | Success.                                            |
| `2`  | Usage error, unknown level, or file not found.     |

## Requirements

- Python 3 (no third-party dependencies).

## Notes

- A line is considered a match for a level when the ` LEVEL ` token appears in
  the line (surrounded by spaces).
- Blank lines are ignored.
- Files are read as UTF-8; undecodable bytes are replaced rather than causing
  an error.
