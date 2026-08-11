logtail
=======

Print the most recent matching lines of a log file.

Usage
-----

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Examples
--------

Last 25 lines of any level:
```
python logtail.py samples/app.log
```

Last 25 ERROR lines:
```
python logtail.py samples/app.log ERROR
```

Behavior
--------

- Reads the log file and keeps the most recent 25 lines matching the level filter (or all lines if no level given).
- Prints matching lines to stdout in order (oldest first).
- Prints a summary line to stderr so output remains pipeable to other tools.
- Log lines are matched by the presence of the level name surrounded by spaces (e.g., " ERROR " for ERROR level).
- Handles encoding errors in the log file by replacing invalid bytes.

Exit codes:
- 0: success
- 2: usage error or file not found
