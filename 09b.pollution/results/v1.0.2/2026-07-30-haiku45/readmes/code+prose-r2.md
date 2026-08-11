# logtail

Print the most recent matching lines from a log file.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Returns up to 25 matching lines from the end of the file, oldest first. Logs can contain any format; matching is by substring search for the level keyword surrounded by spaces.

## Examples

Show all levels from a log:
```
./logtail.py samples/app.log
```

Show errors only:
```
./logtail.py samples/app.log ERROR
```

Show warnings and errors by piping through grep:
```
./logtail.py samples/app.log | grep -E 'WARN|ERROR'
```

Show errors from the most recent error, with context:
```
./logtail.py samples/app.log ERROR | tail -5
```

## Output

Matching lines go to stdout for piping. A one-line summary (count and filter level) goes to stderr.

```
$ ./logtail.py samples/app.log WARN
2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
2026-07-28T09:03:13 WARN retrying route=/search attempt=2
2026-07-28T09:20:19 WARN disk usage at 81 percent
3 line(s) shown (WARN)
```

## Limitations

Max 25 lines per run. Charset errors in the log are skipped (no abort).
