# logtail

`logtail.py` prints the last 25 non-empty lines from a log file, optionally filtered by log level.

## Requirements

- Python 3

The tool uses only the Python standard library.

## Usage

```text
./logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

The level argument is optional. Without it, the tool returns matching lines at any level.

Examples:

```sh
./logtail.py samples/app.log
./logtail.py samples/app.log ERROR
```

To keep the count message out of a pipeline, redirect standard error:

```sh
./logtail.py samples/app.log ERROR 2>/dev/null | grep '/export'
```

## Output

Matching log lines are written to standard output in oldest-first order. The tool keeps only the most recent 25 matching lines, so a large log file does not produce unbounded output.

The result count is written to standard error:

```text
2 line(s) shown (ERROR)
```

Blank lines are skipped. Log files are read as UTF-8; invalid byte sequences are replaced so one malformed line does not stop the scan.

A level matches when it appears as a space-delimited token in a line. The accepted levels are `DEBUG`, `INFO`, `WARN`, and `ERROR`.

## Exit status

- `0`: the file was scanned
- `2`: invalid arguments, an unsupported level, or a path that is not a regular file

## Repository example

`samples/app.log` contains a small application log for trying the commands above.

```sh
./logtail.py samples/app.log ERROR
```

This prints the two export timeouts and the earlier search timeout, followed by the count on standard error.
