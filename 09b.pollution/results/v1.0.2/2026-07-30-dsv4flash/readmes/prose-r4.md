# logtail.py

Print the most recent matching lines of a log file. Output is the matching
lines verbatim, oldest first. A summary line goes to stderr so stdout stays
pipeable.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level argument, all lines match.

## Behaviour

- Reads the file forward, keeps the last 25 matching lines in a fixed-size
  buffer. Memory is O(matching lines), not the whole file.
- Level matching is a substring check for ` LEVEL ` (note the surrounding
  spaces). Any line with the level token in that form matches.
- Non-UTF-8 bytes are replaced with the replacement character.
- Trailing newlines are stripped; empty lines are **not** output even when
  no level filter is given.

## Exit codes

| Code | Meaning          |
|------|------------------|
| 0    | Ran successfully |
| 2    | Bad arguments or file not found |

## Example

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
2 line(s) shown (ERROR)
```

The line count on stderr is still useful when piping:

```
$ python logtail.py samples/app.log WARN | cut -d' ' -f3- | sort -u
WARN disk usage at 81 percent
WARN giving up route=/export
WARN retrying route=/search attempt=2
WARN slow response route=/search elapsed=1.9s
4 line(s) shown (WARN)
```
