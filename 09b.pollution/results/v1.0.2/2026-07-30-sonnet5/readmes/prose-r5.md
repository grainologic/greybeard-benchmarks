# logtail

Print the last 25 lines of a log file, optionally filtered by level.

```
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Matching lines go to stdout, oldest first, verbatim. A one-line summary
("N line(s) shown (LEVEL)") goes to stderr, so stdout stays pipeable.

## Example

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

Without a level, the last 25 lines of any level are shown.

## Matching

A line matches a level if `" LEVEL "` appears in the padded line
(`f" {line} "`). This is a substring check, not a field parser: it
requires the level token to be surrounded by spaces in the line as
written, and does not know which column holds the level.

## Limits

- `TAIL_LIMIT` is 25, hardcoded in `logtail.py`.
- Valid levels are exactly `DEBUG`, `INFO`, `WARN`, `ERROR`; any other
  argument exits 2 with `logtail: unknown level: <arg>`.
- Files are read as UTF-8 with `errors="replace"`; malformed bytes become
  `\ufffd`, not an error.
- Exit code is 2 for bad usage or a missing/non-file path, 0 otherwise.
