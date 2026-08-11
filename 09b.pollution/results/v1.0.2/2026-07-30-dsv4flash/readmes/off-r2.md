# logtail.py

**logtail.py** is a lightweight command-line tool that displays the most recent matching lines from a log file. It filters log output by severity level and always shows the matching lines in chronological order (oldest first), making it easy to see the tail end of relevant log events.

## Features

- **Level filtering** – Show only `DEBUG`, `INFO`, `WARN`, or `ERROR` lines.
- **Always oldest-first** – Matched lines are printed in the order they appear in the file, so you see the full sequence of recent events.
- **Pipe-friendly** – Matching lines go to stdout; a summary line is printed to stderr so it won't interfere with pipes or redirects.
- **UTF-8 safe** – Uses `errors="replace"` so non-decodable bytes don't crash the tool.

## Usage

```
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

### Examples

```bash
# Show the last 25 log lines of any level
python logtail.py samples/app.log

# Show only ERROR lines
python logtail.py samples/app.log ERROR

# Show only WARN lines
python logtail.py samples/app.log WARN

# Pipe output to another command (summary goes to stderr)
python logtail.py samples/app.log ERROR | grep timeout
```

### Sample output

```
$ python logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## How it works

The tool reads the file line by line. It keeps a sliding window of up to 25 lines (the `TAIL_LIMIT` constant) that match the requested level. When a matching line is encountered and the window is full, the oldest line is dropped before the new line is appended. This guarantees that you always see the **last N matching lines**, in file order, without having to load the entire file into memory.

### Log format

The tool doesn't enforce a strict log format — it simply checks whether a given **level keyword** (e.g. `ERROR`) appears as a space-delimited token in the line. This matches common log formats like:

```
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
```

Level matching uses `f" {level} " in f" {line} "`, so partial substring matches (e.g. `ERROR` matching `ERROR_HANDLER`) are avoided.

## Files

| Path | Description |
|------|-------------|
| `logtail.py` | The main script |
| `samples/app.log` | A sample log file for testing |

## License

This is a personal utility script. No license specified.
