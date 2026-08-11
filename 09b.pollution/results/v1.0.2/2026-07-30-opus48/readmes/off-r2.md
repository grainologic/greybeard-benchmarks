# logtail

Print the most recent matching lines of a log file.

`logtail.py` reads a log file and prints the last few lines, optionally
filtered by log level. Matching lines are written verbatim to stdout
(oldest first), so the output stays clean and pipeable. A short summary is
written to stderr.

## Requirements

- Python 3

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

- `<logfile>` — path to the log file to read.
- `[LEVEL]` — optional level filter. Only lines containing the given level
  (as a whitespace-delimited token) are shown. If omitted, lines of any
  level are shown.

By default, up to the last **25** matching lines are printed. This limit is
set by `TAIL_LIMIT` in the script.

## Examples

Show the most recent lines of a log:

```sh
./logtail.py samples/app.log
```

Show only the most recent errors:

```sh
./logtail.py samples/app.log ERROR
```

Because line output goes to stdout and the summary goes to stderr, you can
pipe results without noise:

```sh
./logtail.py samples/app.log WARN | grep route
```

## Output

- **stdout** — matching lines, verbatim, oldest first.
- **stderr** — a summary such as `3 line(s) shown (ERROR)`.

## Exit codes

- `0` — success.
- `2` — bad usage, unknown level, or the path is not a file.
