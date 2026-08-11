# logtail

`logtail.py` prints the last 25 non-empty lines from a log file. It can limit the output to `DEBUG`, `INFO`, `WARN`, or `ERROR` lines.

Matching lines go to stdout in their original order. A count goes to stderr, so stdout can be piped or redirected without including the count.

## Requirements

Python 3.6 or later. The script has no third-party dependencies.

## Usage

```text
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Print the last 25 non-empty lines:

```sh
python3 logtail.py samples/app.log
```

Print the last 25 error lines:

```sh
python3 logtail.py samples/app.log ERROR
```

Given the included sample, the second command writes these lines to stdout:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

It writes the summary to stderr:

```text
3 line(s) shown (ERROR)
```

Redirect only the matching lines:

```sh
python3 logtail.py samples/app.log WARN > warnings.log
```

On Unix-like systems, the script can also be made executable:

```sh
chmod +x logtail.py
./logtail.py samples/app.log WARN
```

## Matching behavior

- Level names are case-sensitive.
- A level must appear as a space-delimited token. For example, `ERROR` matches `2026-07-28 ERROR failed` but not `ERROR_CODE=5`.
- Empty lines are skipped.
- Files are read one line at a time. At most 25 matching lines are retained in memory.
- Invalid UTF-8 bytes are replaced while reading.

## Exit status

- `0`: the file was read successfully, including when no lines matched.
- `2`: the arguments, level, or file path were invalid.
