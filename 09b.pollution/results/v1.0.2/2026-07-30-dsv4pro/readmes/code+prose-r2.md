# logtail

Print the most recent matching lines of a log file. Output is the matching
lines verbatim, oldest first. A summary goes to stderr so you can pipe the
line output.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, all lines are included. With a level, only lines containing
that word are matched. Matching is whitespace-delimited: `WARN` does not match
`WARNING`.

The last 25 matching lines are shown. Blanks are skipped.

## Example

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## Requirements

Python 3. No dependencies outside the stdlib.
