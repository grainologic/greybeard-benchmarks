# logtail

`logtail.py` prints the 25 most recent non-empty lines from a log file. An optional level filter accepts `DEBUG`, `INFO`, `WARN`, or `ERROR`.

The file is read one line at a time, and matching lines are printed oldest first. A count is written to standard error so standard output can be piped to another command.

## Requirements

- Python 3
- No third-party packages

## Usage

```text
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Show the latest lines at any level:

```console
$ python logtail.py samples/app.log
```

Show only errors:

```console
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

On systems that honor the executable bit, it can also be run directly:

```console
$ ./logtail.py samples/app.log WARN
```

## Piping output

Log lines go to standard output. The final count goes to standard error.

```console
$ python logtail.py samples/app.log ERROR 2>/dev/null | grep export
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

## Behavior

- At most 25 matching lines are retained and printed.
- Empty lines are skipped.
- Level matching is case-sensitive.
- Input is decoded as UTF-8; invalid bytes are replaced.
- Exit status is `0` on success and `2` for invalid arguments, an unknown level, or a path that is not a file.
