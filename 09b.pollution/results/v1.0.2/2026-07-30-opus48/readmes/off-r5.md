# logtail

Print the most recent matching lines of a log file, optionally filtered by log level.

The matching lines are written to **stdout** verbatim, oldest first, so the
output stays clean and pipeable. A short summary is written to **stderr**.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

- `<logfile>` — path to the log file to read.
- `[LEVEL]` — optional log level filter. Must be one of `DEBUG`, `INFO`,
  `WARN`, or `ERROR`. When omitted, lines of any level are shown.

By default, at most the last **25** matching lines are printed (see
`TAIL_LIMIT` in `logtail.py`).

## Examples

Show the last matching lines of a log:

```sh
./logtail.py samples/app.log
```

Show only `ERROR` lines:

```sh
./logtail.py samples/app.log ERROR
```

Pipe the output to another tool (the summary on stderr won't interfere):

```sh
./logtail.py samples/app.log WARN | grep route
```

## Behavior

- Lines are matched against the given level by looking for the level token
  surrounded by spaces (e.g. ` ERROR `).
- Empty lines are skipped.
- Output is the matching lines verbatim, oldest first.
- A summary such as `3 line(s) shown (ERROR)` is printed to stderr.

## Exit codes

| Code | Meaning                                             |
|------|-----------------------------------------------------|
| `0`  | Success.                                            |
| `2`  | Bad usage, unknown level, or path is not a file.    |

## Requirements

- Python 3

No third-party dependencies are required.
