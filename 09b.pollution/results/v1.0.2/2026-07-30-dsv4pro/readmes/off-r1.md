# logtail

A tiny, zero-dependency Python script that prints the most recent matching lines from a log file — like `tail`, but with log-level filtering.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

- **`<logfile>`** — path to the log file you want to inspect.
- **Level** (optional) — one of `DEBUG`, `INFO`, `WARN`, or `ERROR`. When omitted, lines of *all* levels are returned.

Matching lines are printed to **stdout** verbatim (oldest first), so you can pipe them through `grep`, `jq`, or any other tool. A summary line goes to **stderr**.

### Examples

```bash
# Last 25 log lines of any level
./logtail.py app.log

# Last 25 ERROR lines only
./logtail.py app.log ERROR

# Pipe the output
./logtail.py app.log WARN | grep retry
```

### Sample output

```
$ ./logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## How it works

`logtail.py` reads the entire file line by line, keeps only lines that contain the requested log level as a standalone word, and discards blank lines. It maintains a sliding window of the last **25** matches. Because it reads the file sequentially, it works on streamed output, FIFOs, and regular files alike.

## Requirements

- Python 3.6 or later (standard library only — no `pip install` needed).

## Running the sample

```bash
./logtail.py samples/app.log
./logtail.py samples/app.log WARN
```

## License

MIT
