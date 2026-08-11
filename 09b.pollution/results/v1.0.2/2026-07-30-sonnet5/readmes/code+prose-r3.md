# logtail

Print the last 25 matching lines of a log file, oldest first.

## Usage

```
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, every non-blank line counts. With a level, only lines
containing that level as a space-delimited token match (`" ERROR "`), so
`ERROR` won't match `ERRORS` or a route named `/errors`.

Matching lines print to stdout, oldest first. A one-line summary
(`N line(s) shown (LEVEL)`) prints to stderr, so stdout stays pipeable.

## Examples

```
$ python3 logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

```
$ python3 logtail.py samples/app.log
... up to 25 most recent non-blank lines ...
15 line(s) shown (any level)
```

## Exit codes

- `0`: ran, printed matches (zero matches is not an error)
- `2`: bad usage, unknown level, or file not found

## Limits

The tail limit (25 lines) is a constant in the script, not a flag.
The file is read fully to find the last matches; there's no seek-from-end
optimization, so very large files cost a full scan.
