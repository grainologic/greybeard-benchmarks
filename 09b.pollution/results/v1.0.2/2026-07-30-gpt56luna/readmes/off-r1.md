# logtail

`logtail.py` is a small, dependency-free command-line utility for showing the most recent lines from a log file. It can optionally filter by log level while keeping the output suitable for use in a pipeline.

## Requirements

- Python 3
- A readable text log file

No third-party packages are required.

## Usage

```text
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

On Unix-like systems, the script can also be run directly:

```bash
./logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

If no level is supplied, lines from any level are shown. For example:

```bash
# Show the latest matching lines from any level
python logtail.py samples/app.log

# Show only the latest ERROR lines
python logtail.py samples/app.log ERROR
```

Example output for the second command:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

The matching log lines are written to **stdout**, oldest first. A summary is written to **stderr**, so the lines can be redirected or piped without including the summary:

```bash
python logtail.py samples/app.log WARN > warnings.log
python logtail.py samples/app.log ERROR | grep timeout
```

## Behavior

- Returns at most the last **25** non-empty matching lines.
- Preserves the order of those lines (oldest to newest).
- Matches the supported level as a space-delimited token, such as ` INFO ` or ` ERROR `.
- Reads the file from beginning to end and keeps only the required tail in memory; it does not modify the log.
- Decodes text as UTF-8 and replaces invalid byte sequences instead of failing.
- Prints a count summary in the form `N line(s) shown (<level>)` to stderr.

The tool is intended for logs whose level appears as a token separated by spaces, like the included `samples/app.log` file. It does not parse timestamps, JSON, or other structured log formats.

## Errors and exit codes

The command exits with status `0` after a successful read, including when no lines match. It exits with status `2` when:

- the arguments are missing or invalid;
- the requested level is not `DEBUG`, `INFO`, `WARN`, or `ERROR`; or
- the supplied path is not a regular file.

Errors and usage information are written to stderr.

## Repository layout

```text
.
├── logtail.py          # command-line program
└── samples/
    └── app.log         # example input log
```

## License

No license is currently specified for this project.
