# logtail

Print the last 25 matching lines of a log file, oldest first.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With no level, the last 25 non-blank lines are printed. With a level, only
lines containing that level as a space-delimited token are considered, and
the last 25 of those are printed.

A one-line summary (count and level) goes to stderr, so stdout stays
pipeable:

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## Behaviour

- Levels are matched as `" LEVEL "` inside the line, so `ERROR` won't match a
  line where `ERROR` only appears as part of another word.
- Blank lines are skipped.
- Malformed UTF-8 bytes are replaced rather than raising an error.
- Exit code 2 on bad arguments, missing file, or unknown level; 0 otherwise.

## Limits

- The tail size (25) is a constant in the script, not a flag.
- Only one level can be filtered at a time.
