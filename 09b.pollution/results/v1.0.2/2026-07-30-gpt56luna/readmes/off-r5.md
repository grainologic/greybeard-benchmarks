# logtail

`logtail.py` prints the most recent lines from a log file, optionally filtered by log level. Matching log lines are written to standard output in their original order, while a short summary is written to standard error so the output can be safely piped to another command.

## Requirements

- Python 3
- A readable text log file

The script reads files as UTF-8 and replaces invalid byte sequences rather than failing.

## Usage

```text
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

If no level is supplied, lines at any level are included. At most the last 25 matching, non-empty lines are shown.

### Examples

Show the last matching lines from a log:

```bash
python3 logtail.py samples/app.log
```

Show only errors:

```bash
python3 logtail.py samples/app.log ERROR
```

Pipe the line output to another command:

```bash
python3 logtail.py samples/app.log WARN | grep 'route=/search'
```

For the sample log, filtering for `ERROR` produces:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

The summary (`3 line(s) shown (ERROR)`) is printed to standard error, not standard output.

## Behavior

- Results are emitted oldest first, preserving their order in the file.
- Only the final 25 matching lines are retained; the whole file does not need to fit in memory.
- Blank lines are ignored.
- A line matches a level when the level appears as a space-delimited token (for example, `INFO` in `INFO request completed`).
- Log lines are printed without their trailing newline being added to the retained text; `print` adds the normal output newline.
- The supported levels are `DEBUG`, `INFO`, `WARN`, and `ERROR`.

## Exit status

- `0` — the file was processed successfully, including when no lines matched.
- `2` — invalid usage, an unknown level, or the supplied path is not a regular file.

Errors and usage information are printed to standard error.

## License

No license has been specified for this project.
