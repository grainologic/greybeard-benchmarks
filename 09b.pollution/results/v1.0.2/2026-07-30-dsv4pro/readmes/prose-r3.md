# logtail

Prints the last 25 lines of a log file, optionally filtered by level. Output goes to stdout (pipeable); a one-line summary goes to stderr.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

If no level is given, all lines are matched.

## Examples

```sh
# all recent lines
python logtail.py app.log

# errors only
python logtail.py app.log ERROR

# pipe into grep
python logtail.py app.log WARN | grep "disk"
```

## How it works

Reads the file line by line, keeps the last 25 that match the requested level. The whole file is scanned, so there is no window-miss problem, but very large files cost one full pass.

Level detection looks for ` LEVEL ` as a word in the line, so a line must have the level token separated by spaces. The sample log uses ISO timestamps and plain key=value pairs; any format with that spacing works.
