# logtail

A tiny, zero-dependency tool that prints the **most recent matching lines** of a log file. Filter by log level or see everything — matching lines go to stdout, a summary goes to stderr, so you can pipe output directly into other commands.

## Usage

```
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

- `<logfile>` — path to the log file
- optional level filter — one of `DEBUG`, `INFO`, `WARN`, `ERROR`

### Examples

```bash
# Show the last 25 lines of any level
python logtail.py app.log

# Show only the last 25 ERROR lines
python logtail.py app.log ERROR
```

With the included sample file:

```bash
$ python logtail.py samples/app.log
2026-07-28T09:07:52 DEBUG cache evict keys=214
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
2026-07-28T09:11:36 WARN giving up route=/export
2026-07-28T09:12:00 INFO request route=/export status=502
2026-07-28T09:15:44 INFO request route=/health status=200
2026-07-28T09:20:19 WARN disk usage at 81 percent
2026-07-28T09:25:03 INFO request route=/health status=200
8 line(s) shown (any level)

$ python logtail.py samples/app.log ERROR
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
2 line(s) shown (ERROR)
```

## Pipe-friendly

Matching lines print to **stdout**. The summary (`N line(s) shown`) prints to **stderr**, so you can safely pipe the results:

```bash
python logtail.py app.log ERROR | wc -l      # counts only the log lines
python logtail.py app.log | grep upstream     # filter further with grep
```

## Requirements

Python 3.6+. No external dependencies.

## Files

| Path            | Description                        |
|-----------------|------------------------------------|
| `logtail.py`    | The tool                           |
| `samples/app.log` | Sample log file for testing       |
