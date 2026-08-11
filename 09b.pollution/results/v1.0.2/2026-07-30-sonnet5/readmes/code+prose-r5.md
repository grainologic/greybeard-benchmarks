# logtail

Print the last matching lines of a log file, oldest first.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, the last 25 lines of the file are printed. With a level,
the last 25 lines containing that level are printed; other lines are
skipped, and the 25-line window only counts matches.

Matched lines go to stdout, so output stays pipeable. A one-line summary
("N line(s) shown (LEVEL)") goes to stderr.

## Example

```
$ logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## Exit codes

- `0`: success, including zero matches.
- `2`: bad usage, unknown level, or the path is not a file.

## Notes

- Level matching looks for the level as a space-delimited token anywhere
  on the line (` ERROR `), not just in a fixed column. A message body
  containing the literal token can produce a false match.
- The whole file is read to find the tail; there is no seek-from-end
  optimization. Fine for the log sizes this has been used on; a large
  file (multi-GB) will be slow.
