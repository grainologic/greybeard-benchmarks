# logtail

`logtail.py` prints the 25 most recent non-empty lines from a log file. It can filter lines by the space-delimited levels `DEBUG`, `INFO`, `WARN`, and `ERROR`.

The matching lines go to stdout in their original order. A count goes to stderr, which keeps stdout suitable for pipes.

## Requirements

- Python 3.6 or later
- Python standard library

## Usage

```text
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Print the latest lines at any level:

```sh
python logtail.py samples/app.log
```

Print only errors:

```sh
python logtail.py samples/app.log ERROR
```

The sample file produces:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

and writes this summary to stderr:

```text
3 line(s) shown (ERROR)
```

Redirect or pipe stdout; the summary remains on stderr:

```sh
python logtail.py samples/app.log ERROR > errors.log
python logtail.py samples/app.log WARN | grep route=
```

To suppress the summary, redirect stderr:

```sh
python logtail.py samples/app.log 2>/dev/null
```

## Behavior

- Reads the file sequentially and retains at most 25 matching lines.
- Prints retained lines oldest first.
- Skips empty lines.
- Replaces invalid UTF-8 input bytes while reading.
- Treats a level as a match when it appears as a space-delimited token.
- Exits with status `0` after reading a valid file.
- Exits with status `2` for invalid arguments, an unknown level, or a missing or non-regular file path.
