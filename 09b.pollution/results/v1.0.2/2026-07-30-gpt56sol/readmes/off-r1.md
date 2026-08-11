# logtail

`logtail.py` prints the 25 most recent non-empty lines from a log file, optionally filtered by log level. Matching lines are written to standard output in their original order, while a short summary is written to standard error so the output remains easy to pipe into other commands.

## Requirements

- Python 3
- No third-party dependencies

## Usage

```text
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Pass a file with no level to show its last 25 non-empty lines:

```sh
python logtail.py samples/app.log
```

Filter the output to one of the supported, case-sensitive levels:

```sh
python logtail.py samples/app.log ERROR
```

Example output:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

The summary is emitted separately on standard error:

```text
3 line(s) shown (ERROR)
```

This makes pipelines operate only on matching log lines:

```sh
python logtail.py samples/app.log WARN | grep route=
```

On Unix-like systems, you can also make the script executable and invoke it directly:

```sh
chmod +x logtail.py
./logtail.py samples/app.log WARN
```

## Behavior

- Reads the input as UTF-8 and replaces invalid byte sequences rather than failing.
- Ignores empty lines.
- Recognizes `DEBUG`, `INFO`, `WARN`, and `ERROR` as space-delimited, uppercase fields.
- Keeps at most 25 matching lines and prints them oldest first.
- Scans the file once and keeps only the retained lines in memory.
- Reads an existing file and exits; it does not follow new output like `tail -f`.

To redirect or suppress the summary, handle standard error separately:

```sh
# Save matching lines while displaying the summary in the terminal
python logtail.py app.log ERROR > errors.log

# Suppress the summary
python logtail.py app.log ERROR 2>/dev/null
```

## Exit status

- `0` — the file was read successfully, even if no lines matched.
- `2` — invalid arguments, an unsupported level, or a path that is not a file.

Run the command without arguments, or with `-h`/`--help`, to display the usage line. Help is written to standard error and currently exits with status `2`.
