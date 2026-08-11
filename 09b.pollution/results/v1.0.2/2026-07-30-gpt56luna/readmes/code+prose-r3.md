# logtail

`logtail.py` prints the last 25 non-empty lines from a log file. It can also filter those lines by log level. Matching lines are printed oldest first, so the output can be piped to another command. A count summary is written to stderr.

## Requirements

- Python 3
- No third-party packages

## Usage

```text
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With no level, `logtail.py` shows lines from any level:

```console
$ python3 logtail.py samples/app.log
2026-07-28T09:00:01 INFO service started pid=4112
2026-07-28T09:00:02 DEBUG config loaded from /etc/app.toml
2026-07-28T09:00:05 INFO listening on :8080
2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
2026-07-28T09:02:40 INFO request route=/health status=200
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:03:13 WARN retrying route=/search attempt=2
2026-07-28T09:03:15 INFO request route=/search status=200
2026-07-28T09:07:52 DEBUG cache evict keys=214
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
2026-07-28T09:11:36 WARN giving up route=/export
2026-07-28T09:12:00 INFO request route=/export status=502
2026-07-28T09:15:44 INFO request route=/health status=200
2026-07-28T09:20:19 WARN disk usage at 81 percent
2026-07-28T09:25:03 INFO request route=/health status=200
16 line(s) shown (any level)
```

Filter by level:

```console
$ python3 logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

The summary goes to stderr, so stdout remains suitable for pipelines:

```console
$ python3 logtail.py samples/app.log WARN > warnings.log
```

## Behavior

- Reads the file from start to finish and retains only the last 25 matching lines.
- Removes the trailing newline from each printed line.
- Skips empty lines.
- Recognizes `DEBUG`, `INFO`, `WARN`, and `ERROR` as level tokens surrounded by spaces.
- Reads text as UTF-8 and replaces undecodable bytes.
- Returns exit code `0` on success and `2` for invalid arguments, an unknown level, or a path that is not a regular file.

The script does not follow a growing file. Run it again to read new log entries.
