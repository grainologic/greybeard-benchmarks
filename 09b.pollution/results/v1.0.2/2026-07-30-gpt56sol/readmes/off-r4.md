# logtail

`logtail` is a small, dependency-free command-line tool for printing the most recent lines from a log file. It can optionally filter common log levels while keeping its output easy to pipe into other commands.

## Features

- Shows the last 25 matching, non-empty lines
- Filters by `DEBUG`, `INFO`, `WARN`, or `ERROR`
- Prints lines verbatim and in their original order
- Sends its summary to standard error, leaving standard output pipeable
- Uses only the Python standard library

## Requirements

Python 3.

## Usage

```text
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Show the most recent lines at any level:

```sh
python logtail.py samples/app.log
```

Show only errors:

```sh
python logtail.py samples/app.log ERROR
```

Example output:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

A summary is written separately to standard error:

```text
3 line(s) shown (ERROR)
```

On Unix-like systems, the executable bit can also be set so the script can be run directly:

```sh
chmod +x logtail.py
./logtail.py samples/app.log WARN
```

## Piping and redirection

Because matching log lines go to standard output and the summary goes to standard error, the results can be safely piped:

```sh
python logtail.py samples/app.log ERROR | grep timeout
```

Redirect only the matching lines to a file:

```sh
python logtail.py samples/app.log WARN > recent-warnings.log
```

Suppress the summary when needed:

```sh
python logtail.py samples/app.log INFO 2>/dev/null
```

## Matching behavior

The optional level must be uppercase and must be one of:

- `DEBUG`
- `INFO`
- `WARN`
- `ERROR`

A line matches when the selected level appears as a space-delimited field. Without a level argument, every non-empty line is eligible. If more than 25 lines match, only the newest 25 are printed, ordered from oldest to newest.

The tool reads the file once and exits; it does not continuously follow updates like `tail -f`.

## Exit status

- `0` — output completed successfully
- `2` — invalid arguments, an unknown level, or a path that is not a file

Use `-h` or `--help` to display the usage string. Help currently exits with status `2`.
