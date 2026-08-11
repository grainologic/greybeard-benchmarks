# logtail.py

Print the most recent matching lines from a log file. Output is the matching
lines verbatim, oldest first. A summary line goes to stderr so stdout stays
pipeable.

## Usage

```
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level argument, every non-empty line is shown.

### Examples

```
$ python logtail.py samples/app.log
2026-07-28T09:11:36 WARN giving up route=/export
2026-07-28T09:12:00 INFO request route=/export status=502
2026-07-28T09:15:44 INFO request route=/health status=200
2026-07-28T09:20:19 WARN disk usage at 81 percent
2026-07-28T09:25:03 INFO request route=/health status=200
5 line(s) shown (any level)
```

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

```
$ python logtail.py missing.log
logtail: not a file: missing.log
```

```
$ python logtail.py
usage: logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

## How it works

The file is read line by line. Lines matching the requested level (or all
non-empty lines when no level is given) are kept in a sliding buffer of up to
25 entries. When the buffer is full, the oldest line is dropped before the new
one is appended. This avoids loading the entire file into memory.

A match checks whether ` LEVEL ` (e.g. ` ERROR `) appears as a substring in
the line. The level match is case-sensitive and space-delimited, so it does
not match partial tokens or log labels embedded in longer words.

## Non-goals

- **Follow mode.** logtail does not watch the file for new lines (no `-f`).
  Use `tail -f | logtail` if you need streaming.
- **Regex or multi-level filtering.** Pass through `grep` for anything beyond
  a single named level.
- **Large-file seek.** logtail reads from the start. For files larger than
  available memory, use `tail -n 1000 | python logtail.py`.
