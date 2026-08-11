# logtail

`logtail.py` prints the 25 most recent non-empty lines from a log file. It can filter lines by the levels `DEBUG`, `INFO`, `WARN`, and `ERROR`.

Matching lines go to standard output in their original order. A count goes to standard error, leaving standard output available for pipes and redirects.

## Requirements

Python 3. The script uses only the standard library.

## Usage

```text
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Print the last 25 non-empty lines:

```console
$ python logtail.py samples/app.log
2026-07-28T09:00:01 INFO service started pid=4112
2026-07-28T09:00:02 DEBUG config loaded from /etc/app.toml
...
16 line(s) shown (any level)
```

Print only errors:

```console
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

The summary shown in these terminal examples is written to standard error. Redirecting output captures only the log lines:

```sh
python logtail.py app.log WARN > recent-warnings.log
```

## Matching and file handling

- A level matches as a space-delimited field, including at the start or end of a line.
- Filtering is case-sensitive.
- Empty lines are skipped.
- The whole file is scanned. Output is limited to the 25 most recent matches.
- Files are read as UTF-8. Invalid byte sequences are replaced during decoding.

## Exit status

- `0`: the file was read successfully, including when no lines matched.
- `2`: invalid arguments, an unknown level, or a path that is not a file.

Run `python logtail.py --help` to print the usage line. Help also exits with status `2`.
