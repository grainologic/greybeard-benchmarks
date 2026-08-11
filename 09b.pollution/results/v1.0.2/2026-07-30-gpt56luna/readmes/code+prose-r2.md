# logtail

`logtail.py` prints the last matching lines from a log file. It keeps output on stdout pipeable and writes the count summary to stderr.

## Requirements

- Python 3
- No third-party dependencies

## Usage

```text
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, it shows the last 25 non-empty lines. With a level, it shows the last 25 non-empty lines containing that level token. Matching lines are printed oldest first.

The supported levels are `DEBUG`, `INFO`, `WARN`, and `ERROR`.

## Examples

Show the most recent entries at any level:

```sh
python logtail.py samples/app.log
```

Show only errors:

```sh
python logtail.py samples/app.log ERROR
```

The matching lines go to stdout. The summary goes to stderr:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

Because the summary uses stderr, the log lines can be piped without it:

```sh
python logtail.py samples/app.log ERROR | grep /export
```

## Exit codes

- `0`: command completed
- `2`: invalid arguments, an unsupported level, or a path that is not a regular file

Unreadable files or other file-opening errors are reported by Python and return a nonzero exit code.

## Notes

The script reads the file from the beginning and retains only the most recent 25 matching lines, so it does not require the whole file in memory. It strips trailing newline characters and skips empty lines.
