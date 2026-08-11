# logtail

Print the most recent matching lines from a log file.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Extract up to 25 recent lines matching a severity level (or any level if unspecified).

```
./logtail.py samples/app.log
./logtail.py samples/app.log ERROR
```

Output is the matching lines in chronological order to stdout, pipeable to other commands. A summary count and level filter goes to stderr.

## Example

```
$ ./logtail.py samples/app.log WARN
2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
2026-07-28T09:03:13 WARN retrying route=/search attempt=2
2026-07-28T09:20:19 WARN disk usage at 81 percent
3 line(s) shown (WARN)
```

The script matches lines by searching for the level surrounded by spaces: a line like `2026-07-28T09:01:11 WARN ...` will match `WARN`.

## Requirements

Python 3.6 or later. No dependencies.
