# logtail

`logtail.py` is a small, dependency-free command-line utility for extracting the most recent lines from a log file. It can optionally filter by log level and keeps the output suitable for piping into other commands.

## Requirements

- Python 3
- No third-party packages

## Usage

```text
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

With no level argument, the tool shows the most recent 25 non-empty lines from the file:

```bash
python3 logtail.py samples/app.log
```

To show only a specific level:

```bash
python3 logtail.py samples/app.log ERROR
python3 logtail.py samples/app.log WARN
```

The optional level is case-sensitive and must be one of `DEBUG`, `INFO`, `WARN`, or `ERROR`.

## Output

- Matching log lines are printed to **stdout**, oldest first.
- At most the last 25 matching lines are shown. The limit applies after level filtering.
- Blank lines are ignored.
- The summary is printed to **stderr**, so stdout can be safely piped:

  ```bash
  python3 logtail.py samples/app.log ERROR | grep timeout
  ```

Example summary:

```text
3 line(s) shown (ERROR)
```

The input is read as UTF-8. Invalid byte sequences are replaced rather than causing a decoding failure. Each line is emitted as read, without its trailing newline being added to the stored value.

## Exit codes

| Code | Meaning |
| ---: | --- |
| `0` | The command completed successfully, including when no lines matched. |
| `2` | Invalid usage, an unsupported level, or a path that is not a regular file. |

For help or usage information, pass an invalid argument count. `-h` and `--help` currently print the usage line and exit with status `2`.

## Examples

Show the latest log entries:

```bash
python3 logtail.py /var/log/my-app.log
```

Show the latest errors and save only the log lines to a file:

```bash
python3 logtail.py /var/log/my-app.log ERROR > recent-errors.log
```

Run it directly on Unix-like systems (the script has a Python shebang):

```bash
chmod +x logtail.py
./logtail.py samples/app.log INFO
```

## Log-level matching

A line matches a requested level when that level appears as a whitespace-delimited token, for example:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search
```

This is a simple token check rather than a full log-format parser. Lines without a recognized level are included when no filter is supplied, but are excluded when a level filter is selected.
