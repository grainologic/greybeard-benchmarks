# logtail

Print the last matching lines of a log file, oldest first.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, the last 25 lines of the file are printed. With a level,
the last 25 lines containing that level (matched as `" LEVEL "`) are
printed.

Matching lines go to stdout, verbatim. A one-line summary (`N line(s)
shown (LEVEL)`) goes to stderr, so `logtail.py app.log | grep foo` stays
clean.

## Example

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## Limits

- The 25-line cap (`TAIL_LIMIT`) is fixed in source, not a flag.
- Level matching is a substring check on `" LEVEL "`, so a message body
  containing e.g. `" ERROR "` as literal text would false-match.
- Reads the whole file line by line; no seek-from-end, so cost is O(file
  size) regardless of how few lines match.
