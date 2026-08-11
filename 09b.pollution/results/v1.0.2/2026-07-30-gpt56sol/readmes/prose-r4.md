# logtail

`logtail.py` prints the last 25 non-empty lines from a log file. An optional level filter keeps lines containing `DEBUG`, `INFO`, `WARN`, or `ERROR` as a space-delimited token.

Matching lines go to standard output in their original order. A count goes to standard error, so standard output can be piped or redirected.

## Requirements

Python 3. No third-party packages are required.

## Usage

```text
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Show the last 25 non-empty lines:

```console
$ python logtail.py samples/app.log
2026-07-28T09:00:01 INFO service started pid=4112
...
2026-07-28T09:25:03 INFO request route=/health status=200
16 line(s) shown (any level)
```

Show only errors:

```console
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

Pipe matching lines while leaving the count on the terminal:

```sh
python logtail.py /var/log/app.log WARN | grep 'route=/search'
```

Discard the count when only line output is needed:

```sh
python logtail.py /var/log/app.log ERROR 2>/dev/null
```

The command exits with status `0` after reading a file. Invalid arguments, an unknown level, or a path that is not a file produce a message on standard error and exit with status `2`.

## How it reads files

The script scans the file once and retains at most 25 matching lines in memory. Files are decoded as UTF-8; invalid byte sequences are replaced. Empty lines are skipped.
