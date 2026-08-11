# logtail

`logtail.py` prints the last matching lines from a log file. It keeps output pipeable by writing the matching lines to stdout and a count summary to stderr.

## Requirements

- Python 3
- No third-party packages

## Usage

```text
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

If no level is supplied, the tool includes every supported log level. With a level, it matches lines containing that level as a space-delimited token.

The tool prints at most the 25 most recent non-empty matching lines, in chronological order. Each line is printed without its trailing newline. The summary has this form and goes to stderr:

```text
<N> line(s) shown (<level or any level>)
```

## Examples

Show the latest 25 lines at any level:

```sh
python3 logtail.py samples/app.log
```

Show only the latest error lines:

```sh
python3 logtail.py samples/app.log ERROR
```

Save only log lines while keeping the summary on the terminal:

```sh
python3 logtail.py samples/app.log ERROR > errors.log
```

The sample log contains three `ERROR` lines, so the second command prints:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

## Exit status

- `0`: the file was read and the command completed, including when no lines matched
- `2`: invalid arguments, an unsupported level, or a path that is not a regular file

## Notes

Files are opened as UTF-8. Invalid byte sequences are replaced so a malformed log line does not stop the scan.
