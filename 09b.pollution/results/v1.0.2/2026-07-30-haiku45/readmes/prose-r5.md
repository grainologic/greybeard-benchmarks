# logtail

Extract the last 25 matching lines from a log file.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With no level specified, all lines are returned. With a level, only lines containing that level are returned.

Output goes to stdout (one line per match). A summary goes to stderr.

## Example

```
logtail.py samples/app.log ERROR
```

Returns the 7 most recent ERROR lines from the sample log:

```
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

```
logtail.py samples/app.log
```

Returns the 16 most recent lines of any level.

## Requirements

Python 3.6+
