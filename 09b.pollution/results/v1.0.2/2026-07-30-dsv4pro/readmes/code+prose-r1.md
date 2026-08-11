# logtail

Print the last 25 matching lines of a log file, oldest first.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, all lines are shown. With a level, only lines containing that word are matched.

Output goes to stdout (pipeable). Summary goes to stderr.

## Examples

```
$ python logtail.py samples/app.log
2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
[...]
16 line(s) shown (any level)

$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)

$ python logtail.py app.log ERROR | wc -l
3
```

## Why

`tail -f` streams. `grep` doesn't limit to recent history. `logtail` gives you the last N hits without reading the whole file or needing a regex. It's a single file with no dependencies outside the stdlib.
