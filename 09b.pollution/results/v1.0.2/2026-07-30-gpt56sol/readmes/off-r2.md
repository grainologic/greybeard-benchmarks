# logtail

`logtail` is a small, dependency-free command-line tool that prints the most recent lines from a log file. It can optionally filter entries by severity while preserving their original order and contents.

The tool keeps only the last 25 matching, non-empty lines in memory, so it can process large log files without loading the whole file.

## Requirements

- Python 3
- No third-party packages

## Usage

```text
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Pass a file by itself to show its last 25 non-empty lines:

```console
$ python logtail.py samples/app.log
2026-07-28T09:00:01 INFO service started pid=4112
...
2026-07-28T09:25:03 INFO request route=/health status=200
16 line(s) shown (any level)
```

Pass a level to show only the last 25 entries with that level:

```console
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

Level names are case-sensitive and must be one of:

- `DEBUG`
- `INFO`
- `WARN`
- `ERROR`

A level matches when it appears as a space-delimited field in a line. Matching output is emitted oldest first, exactly as it appeared in the file (apart from the trailing newline).

## Piping output

Log lines are written to standard output. The final count is written to standard error, which keeps pipelines clean:

```console
$ python logtail.py samples/app.log WARN | grep route=
4 line(s) shown (WARN)
2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
2026-07-28T09:03:13 WARN retrying route=/search attempt=2
2026-07-28T09:11:36 WARN giving up route=/export
```

Redirect standard error if the summary is not wanted:

```console
$ python logtail.py samples/app.log INFO 2>/dev/null
```

## Running as an executable

On Unix-like systems, make the script executable and invoke it directly:

```console
$ chmod +x logtail.py
$ ./logtail.py samples/app.log ERROR
```

## Exit status

| Status | Meaning |
| --- | --- |
| `0` | The file was read successfully, including when no lines matched. |
| `2` | Invalid arguments, an unknown level, or a path that is not a regular file. |

Files are read as UTF-8. Invalid byte sequences are replaced rather than causing the command to fail.
