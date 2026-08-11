# logtail

`logtail.py` prints the last 25 non-empty lines from a log file, optionally filtered by log level. Matching lines are printed oldest first. A count summary is written to stderr, so stdout can be piped to another command.

## Requirements

- Python 3
- No third-party dependencies

## Usage

```text
./logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

The level argument is optional. Without it, lines containing any level or no level are included.

Examples:

```sh
# Show the latest 25 matching lines at any level
./logtail.py samples/app.log

# Show only the latest INFO lines
./logtail.py samples/app.log INFO

# Use the output in a pipeline; the summary remains on stderr
./logtail.py samples/app.log ERROR | grep '/export'
```

For `samples/app.log`, the INFO example prints seven lines and writes this to stderr:

```text
7 line(s) shown (INFO)
```

## Filtering

A line matches a requested level when the level appears as a space-delimited token. For example, `INFO` matches `2026-07-28T09:00:01 INFO service started`.

The script reads the file from start to finish and retains only the most recent 25 matching lines. It replaces invalid UTF-8 bytes and removes each line's trailing newline before printing it.

## Errors and exit codes

The script exits with status `0` after a successful read, including when no lines match. It prints an error and exits with status `2` when:

- the argument count is invalid;
- the level is not `DEBUG`, `INFO`, `WARN`, or `ERROR`; or
- the path is not a regular file.

## License

No license has been specified.
