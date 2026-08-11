# logtail

`logtail.py` prints the last 25 non-empty lines from a log file. It can filter those lines by log level and prints them in their original order.

## Requirements

Python 3. The script uses only the standard library.

## Usage

```text
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Print the latest lines at any level:

```sh
python logtail.py samples/app.log
```

Print the latest errors:

```sh
python logtail.py samples/app.log ERROR
```

Example output:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

The script writes log lines to stdout and a count to stderr:

```text
3 line(s) shown (ERROR)
```

This keeps pipelines limited to log data:

```sh
python logtail.py samples/app.log ERROR | grep 'route=/export'
```

## Matching behavior

- The script reads the file from start to finish and retains at most 25 matching lines in memory.
- Empty lines are skipped.
- A level must be an uppercase, space-delimited token such as ` ERROR `.
- Invalid UTF-8 bytes are replaced while reading.

## Exit status

- `0`: the file was read, including when no lines matched
- `2`: invalid arguments, an unknown level, or a path that is not a file
