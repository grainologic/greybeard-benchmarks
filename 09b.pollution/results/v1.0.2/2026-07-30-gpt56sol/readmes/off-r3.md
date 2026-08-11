# logtail

A small, dependency-free command-line tool for viewing the most recent lines in a log file. `logtail.py` can show all log entries or filter them by a standard log level.

The tool prints up to 25 matching lines in chronological order. Log lines go to standard output, while a short summary goes to standard error, so the results can be safely piped into other commands.

## Requirements

- Python 3.6 or newer
- A UTF-8 text log file

No third-party packages are required.

## Usage

```text
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Run it with Python:

```bash
python logtail.py samples/app.log
```

On Unix-like systems, you can also make the script executable and run it directly:

```bash
chmod +x logtail.py
./logtail.py samples/app.log
```

### Filter by log level

Pass one of `DEBUG`, `INFO`, `WARN`, or `ERROR` as the second argument:

```bash
python logtail.py samples/app.log ERROR
```

Example output:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

The terminal will also show this summary, written to standard error:

```text
3 line(s) shown (ERROR)
```

Level matching is case-sensitive and expects the level to appear as a space-delimited field in the line.

## Piping output

Because only log entries are sent to standard output, they can be redirected or piped without including the summary:

```bash
python logtail.py samples/app.log WARN > recent-warnings.log
python logtail.py samples/app.log ERROR | grep timeout
```

To suppress the summary entirely:

```bash
python logtail.py samples/app.log ERROR 2>/dev/null
```

## Behavior

- Reads the file from beginning to end while retaining only the latest 25 matches.
- Prints retained lines oldest first.
- Ignores empty lines.
- Shows every non-empty line when no level is supplied.
- Decodes input as UTF-8 and replaces invalid byte sequences rather than failing.
- Does not follow the file for new entries; it reads the file once and exits.

## Exit codes

| Code | Meaning |
| --- | --- |
| `0` | The file was read successfully, including when no lines matched. |
| `2` | Invalid arguments, an unknown level, or a path that is not a file. |

## Sample data

The repository includes `samples/app.log` for trying the tool:

```bash
python logtail.py samples/app.log WARN
```
