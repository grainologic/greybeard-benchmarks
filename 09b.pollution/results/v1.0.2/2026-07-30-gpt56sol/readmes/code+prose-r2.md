# logtail

`logtail.py` prints the 25 most recent non-empty lines from a log file. It can restrict the output to `DEBUG`, `INFO`, `WARN`, or `ERROR` entries.

The file is scanned line by line, so memory use is limited to the retained lines. Output remains in its original order. Each run reads the current file once; it does not wait for new entries like `tail -f`.

## Requirements

Python 3.6 or later. No third-party packages are required.

## Usage

```text
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level, the command prints the last 25 non-empty lines:

```sh
python3 logtail.py samples/app.log
```

Pass an uppercase level to filter the file:

```sh
python3 logtail.py samples/app.log ERROR
```

This prints:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

Level matching expects the level to be a space-delimited field. For example, `ERROR` matches `2026-07-28T09:03:12 ERROR timeout`, but not `ERROR_CODE=12`.

## Piping output

Matching log lines go to standard output. The count goes to standard error, so log lines can be piped without including the summary:

```sh
python3 logtail.py samples/app.log WARN | grep route=
```

## Exit status

- `0`: the file was read successfully, including when no lines matched
- `2`: invalid arguments, an unknown level, or a path that is not a file

Unreadable files and other I/O errors are reported by Python and return a nonzero status.
