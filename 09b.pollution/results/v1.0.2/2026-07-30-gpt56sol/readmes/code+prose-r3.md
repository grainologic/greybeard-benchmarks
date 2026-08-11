# logtail

`logtail.py` prints the 25 most recent non-empty lines from a log file. It can filter lines by log level and emits matches in their original order.

The script uses only the Python standard library.

## Requirements

- Python 3

## Usage

```text
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Omit the level to include every non-empty line:

```console
$ python logtail.py samples/app.log
2026-07-28T09:00:01 INFO service started pid=4112
2026-07-28T09:00:02 DEBUG config loaded from /etc/app.toml
...
16 line(s) shown (any level)
```

Pass a level to include lines containing that uppercase level as a separate whitespace-delimited token:

```console
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

Matching lines go to standard output. The final count goes to standard error, so redirected or piped output contains only log lines:

```sh
python logtail.py /var/log/app.log WARN > recent-warnings.log
python logtail.py /var/log/app.log ERROR | grep 'route=/export'
```

The file is read sequentially, while only the latest 25 matches are retained in memory. Invalid UTF-8 bytes are replaced when the file is decoded.

## Exit status

| Status | Meaning |
| --- | --- |
| `0` | The file was read successfully, including when no lines matched. |
| `2` | The arguments, level, or file path were invalid. |

`-h` and `--help` print the usage line to standard error and exit with status 2.
