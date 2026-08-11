# logtail

`logtail.py` prints the last 25 non-empty lines from a log file. An optional level filters the lines before the limit is applied. Matching lines go to stdout in file order. A count goes to stderr, so the output can be piped.

## Requirements

- Python 3

## Usage

```text
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With no level, show the last 25 non-empty lines at any level:

```bash
python logtail.py samples/app.log
```

Filter by level:

```bash
python logtail.py samples/app.log ERROR
```

The level matches an uppercase token surrounded by spaces. For example, `ERROR` matches the sample log's `ERROR` field.

Example output:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

The summary is written to stderr:

```text
3 line(s) shown (ERROR)
```

## Behaviour

- Results are oldest first.
- The fixed limit is 25 matching lines.
- The file is scanned from the beginning on each invocation.
- Files are opened as UTF-8; undecodable bytes are replaced.
- Input lines lose their trailing newline but otherwise print verbatim.

## Errors

The command exits with status 2 and prints usage or an error for invalid arguments, an unsupported level, or a path that is not a regular file. It exits with status 0 after a successful scan, including when no lines match.

Examples:

```text
logtail: unknown level: TRACE
logtail: not a file: missing.log
```

## Sample data

`samples/app.log` contains a small application log for local testing:

```bash
python logtail.py samples/app.log WARN
```
