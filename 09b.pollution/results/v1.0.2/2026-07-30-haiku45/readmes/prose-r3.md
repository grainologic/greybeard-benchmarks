# logtail

Extract the last matching lines from a log file, filtered by log level.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Returns up to 25 most recent lines from the file that match the specified level. If no level is given, all non-empty lines are returned. Matching lines are printed to stdout, oldest first. A summary line goes to stderr.

## Example

Given a log file:

```
2026-07-28T09:00:01 INFO service started pid=4112
2026-07-28T09:00:02 DEBUG config loaded from /etc/app.toml
2026-07-28T09:00:05 INFO listening on :8080
2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
2026-07-28T09:02:40 INFO request route=/health status=200
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
```

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

The summary ("3 line(s) shown...") goes to stderr, leaving stdout free for piping.

## Matching

A line matches if the log level appears surrounded by spaces. The pattern ` LEVEL ` is checked anywhere in the line, so it works with any log format that includes the level as a distinct word.
