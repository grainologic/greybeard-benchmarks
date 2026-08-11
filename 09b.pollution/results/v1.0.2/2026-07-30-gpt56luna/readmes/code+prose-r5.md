# logtail

`logtail.py` prints the last 25 non-empty lines from a log file, optionally filtered by level. Matching lines go to stdout in file order. A count goes to stderr, so the output can be piped to another command.

## Requirements

- Python 3
- No third-party packages

## Usage

```text
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With no level, it shows the latest 25 non-empty lines from any level:

```sh
python3 logtail.py samples/app.log
```

To show only a level:

```sh
python3 logtail.py samples/app.log ERROR
```

The level filter matches a space-delimited level token. For example, `ERROR` matches `INFO ERROR retry`, but not `ERRORING`.

## Output

For the sample log, this command prints the three error lines to stdout:

```sh
python3 logtail.py samples/app.log ERROR
```

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

The count is printed separately to stderr:

```text
3 line(s) shown (ERROR)
```

This keeps the matching lines pipeable:

```sh
python3 logtail.py samples/app.log WARN > warnings.log
```

`logtail.py` reads the file from start to finish and retains only the latest 25 matches, so it does not need to load the whole file into memory.

## Errors

The command returns exit code `2` and prints a message to stderr when:

- the file argument is missing or too many arguments are supplied;
- the level is not `DEBUG`, `INFO`, `WARN`, or `ERROR`; or
- the path is not a regular file.

Files are opened as UTF-8. Invalid byte sequences are replaced so one malformed line does not stop processing.
