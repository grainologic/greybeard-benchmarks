# logtail

Print the most recent matching lines of a log file. Output is matching lines
verbatim, oldest first. A count and level label go to stderr so stdout stays
pipeable.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

No filter prints lines at any level.

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## Behaviour

- Scans the file from the start (the whole file must be read to find the last
  N matching lines). Keeps a rolling buffer of the last 25 matches.
- Matching is a substring check against ` LEVEL ` (space-padded) so partial
  tokens like "INFOrmation" do not match.
- Encoding errors are replaced, not fatal.
- Returns exit code 2 for bad arguments, missing file, or unknown level.
