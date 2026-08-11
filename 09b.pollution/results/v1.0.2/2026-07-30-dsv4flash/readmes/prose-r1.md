# logtail

Print the most recent matching lines of a log file. Output is the matching lines verbatim, oldest first. A summary goes to stderr so the line output stays pipeable.

## Usage

```
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level argument, all lines are considered.

## Behaviour

- Reads the file line by line, keeps the last 25 matching lines in memory.
- Line matching checks for the level string bounded by spaces (e.g., ` INFO ` inside the line text). This means the level token must be an exact word match in the line, not a substring.
- Lines that are empty after stripping `\n` are skipped even if they match (they never do, since they contain no level token).
- Output matching lines to stdout in file order (oldest first), then write a count line to stderr.

## Exit codes

| Code | Meaning |
|------|---------|
| 0    | Success, at least zero matching lines printed |
| 2    | Bad arguments, unknown level, or path is not a file |

## Levels

`DEBUG`, `INFO`, `WARN`, `ERROR` -- only these four are accepted. Case-sensitive.

## Example

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## Limits

- Tail limit is hardcoded to 25. Not configurable.
- File is read entirely on every invocation. Not suited for files over a few hundred MB.
- UTF-8 with replacement for decode errors.
