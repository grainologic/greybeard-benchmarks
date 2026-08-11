# logtail

Print the most recent matching lines of a log file.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Output is the matching lines to stdout, oldest first. A summary line goes to stderr, so the output stays pipeable.

## Examples

Show the last 25 lines of any level:
```bash
./logtail.py samples/app.log
```

Show only errors:
```bash
./logtail.py samples/app.log ERROR
```

Pipe to another tool:
```bash
./logtail.py samples/app.log WARN | grep route
```

## How it works

Scans the file from start to finish and keeps the last 25 lines that match the requested level. A level matches if it appears as a word boundary in the line (surrounded by spaces or start/end).

Handles missing files and invalid levels, with error messages to stderr and exit code 2.

## Limits

Maximum 25 lines per call. Log lines are truncated to valid UTF-8 (invalid bytes replaced, not fatal).
