# logtail

`logtail.py` prints the last 25 non-empty lines from a log file. It can limit the output to `DEBUG`, `INFO`, `WARN`, or `ERROR` lines.

Matching lines go to stdout in their original order. A count goes to stderr, so stdout can be piped to another command.

## Requirements

Python 3. No third-party packages are required.

## Usage

```text
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Print the last 25 non-empty lines:

```sh
python3 logtail.py samples/app.log
```

Print the last 25 error lines:

```sh
python3 logtail.py samples/app.log ERROR
```

Example stdout:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

The summary is written separately to stderr:

```text
3 line(s) shown (ERROR)
```

Redirect stderr if a pipeline should receive only log lines:

```sh
python3 logtail.py samples/app.log ERROR 2>/dev/null | grep timeout
```

## Matching rules

A level matches when it appears between spaces, as in ` INFO `. Matching is case-sensitive. The tool reads the whole file line by line, keeps at most 25 matches in memory, and prints the retained lines oldest first. Invalid UTF-8 bytes are replaced while reading.

## Exit status

- `0`: the file was read successfully, including when no lines matched
- `2`: invalid arguments, an unknown level, or a path that is not a file

File errors that occur after validation, such as a permission failure, are reported by Python and return a non-zero status.
