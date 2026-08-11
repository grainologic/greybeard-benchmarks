# logtail

`logtail.py` prints the most recent matching lines from a log file. It is a small, dependency-free command-line tool for quickly inspecting the tail of a log, optionally filtered by log level.

## Requirements

- Python 3
- A readable text log file

## Usage

```text
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

The level argument is optional. If it is omitted, lines at any level are shown.

The tool prints at most the last **25 matching lines**, in their original order (oldest first). Blank lines are ignored. Matching log lines are written to standard output, while a count summary is written to standard error so the output can be piped to another command.

## Examples

Show the last 25 non-blank lines from a log:

```bash
python3 logtail.py samples/app.log
```

Show only the most recent `ERROR` entries:

```bash
python3 logtail.py samples/app.log ERROR
```

Example output for the sample log:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

The summary above is sent to standard error. To save only matching lines to a file:

```bash
python3 logtail.py samples/app.log WARN > warnings.log
```

To use the script directly on systems that support executable scripts:

```bash
./logtail.py samples/app.log INFO
```

## Behavior and exit codes

- Supported levels are `DEBUG`, `INFO`, `WARN`, and `ERROR`.
- A line matches a level when that level appears as a whitespace-delimited field.
- If fewer than 25 lines match, all matching lines are printed.
- A nonexistent path or a path that is not a regular file produces an error and exit code `2`.
- Invalid arguments or an unsupported level produce a usage/error message and exit code `2`.
- A successful invocation exits with code `0`, including when no lines match.

## Development

The implementation uses only the Python standard library. No installation or third-party dependencies are required.

Run it from the repository root with:

```bash
python3 logtail.py samples/app.log
```
