# logtail

Print the last matching lines from a log file.

`logtail.py` writes log lines to stdout, oldest first. It writes a count summary to stderr, so the log output remains pipeable.

## Requirements

- Python 3
- A readable log file

The script uses only the Python standard library.

## Usage

```text
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With no level, it shows the last 25 non-empty lines from any level:

```sh
python3 logtail.py samples/app.log
```

Filter by level:

```sh
python3 logtail.py samples/app.log ERROR
```

Pipe the lines while leaving the summary on the terminal:

```sh
python3 logtail.py samples/app.log WARN | grep 'route='
```

The optional level must be one of `DEBUG`, `INFO`, `WARN`, or `ERROR`. Matching lines are printed verbatim except for their trailing newline. When more than 25 lines match, only the newest 25 are retained, then printed oldest first.

Example with the sample log:

```text
$ python3 logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

The summary appears on stderr. The three log lines above are stdout.

## Exit status

- `0` when the command completes, including when no lines match
- `2` for invalid arguments, an unknown level, or a path that is not a regular file

## Files

- `logtail.py`: command-line tool
- `samples/app.log`: sample input
