# logtail

`logtail.py` prints the last 25 non-empty lines from a log file. You can filter those lines by log level. Matching lines go to stdout in oldest-first order. The count summary goes to stderr, so the output can be piped to another command.

## Requirements

- Python 3

The script uses only the Python standard library.

## Usage

```text
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Show the last 25 non-empty lines at any level:

```console
$ python3 logtail.py samples/app.log
2026-07-28T09:00:01 INFO service started pid=4112
...
2026-07-28T09:25:03 INFO request route=/health status=200
16 line(s) shown (any level)
```

Show only the last 25 lines containing a selected level:

```console
$ python3 logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

The summary is written to stderr. To save only log lines, redirect stdout:

```console
python3 logtail.py samples/app.log WARN > warnings.log
```

## Behaviour

- Reads the file one line at a time.
- Keeps only the most recent 25 matching lines in memory.
- Removes the trailing newline from each displayed line.
- Replaces undecodable bytes while reading as UTF-8.
- Recognizes `DEBUG`, `INFO`, `WARN`, and `ERROR` filters.
- Returns exit code 0 on success.
- Returns exit code 2 for invalid arguments, an unknown level, or a path that is not a file.

A level filter matches the level as a space-delimited field, such as ` INFO `.

## Files

```text
logtail.py        Command-line tool
samples/app.log   Example log file
```

## License

No license file is included in this repository.
