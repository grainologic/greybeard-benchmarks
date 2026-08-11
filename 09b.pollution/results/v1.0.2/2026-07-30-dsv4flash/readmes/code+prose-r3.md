# logtail.py

Print the most recent matching lines of a log file, oldest first. Output goes
to stdout so it can be piped; a summary line goes to stderr.

## Usage

    python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]

Without a level argument, all lines are candidates.

## Example

    $ python logtail.py samples/app.log ERROR
    2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
    2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
    2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
    3 line(s) shown (ERROR)

## Behaviour

- Reads the whole file and keeps the last 25 matching lines.
- Lines that match are printed in file order (oldest first).
- A trailing line reports the count and level to stderr.
- Non-UTF-8 bytes are replaced, never raised.

## Exit codes

| Code | Meaning      |
|------|-------------|
| 0    | Success      |
| 2    | Usage error, unknown level, or path is not a file |

## Files

- `logtail.py` -- the script.
- `samples/app.log` -- a 16-line sample log file used above.
