# logtail

`logtail.py` prints the last 25 non-empty lines from a log file, optionally filtered by log level.

## Requirements

- Python 3
- A readable log file encoded as UTF-8. Invalid byte sequences are replaced when read.

## Usage

```text
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With no level, it prints all non-empty lines. With a level, it prints only lines containing that level as a space-delimited field. Output is in file order, oldest matching line first.

The selected log lines go to standard output. A count is printed to standard error, so the lines can be piped to another command:

```console
$ python3 logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

The final count appears on standard error and may still be visible in a terminal. Redirect it when a pipeline must receive only log lines:

```console
python3 logtail.py samples/app.log WARN 2>/dev/null | wc -l
```

## Behavior

- The limit is 25 matching lines, not 25 physical lines.
- Blank lines are skipped.
- The file is read from beginning to end, so the tool works with regular files without loading the whole file into memory.
- A missing path or a path that is not a regular file produces an error on standard error and exits with status 2.
- An unsupported level produces an error and exits with status 2.
- A successful run exits with status 0, including when no lines match.

## Examples

Print the newest 25 lines at any level:

```console
python3 logtail.py samples/app.log
```

Print only warnings:

```console
python3 logtail.py samples/app.log WARN
```

Show the command syntax:

```console
python3 logtail.py --help
```

`--help` and `-h` print the usage line to standard error and return status 2.
