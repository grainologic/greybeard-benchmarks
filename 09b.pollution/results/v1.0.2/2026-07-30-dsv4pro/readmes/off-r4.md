# logtail

A tiny, zero-dependency CLI tool that prints the most recent matching log
lines from a file — like `tail`, but with log-level filtering.

## Quick start

```bash
# last 25 non-empty lines (any level)
./logtail.py app.log

# last 25 lines at WARN or above
./logtail.py app.log WARN

# last 25 ERROR lines only
./logtail.py app.log ERROR

# pipe matching lines (summary is on stderr)
./logtail.py app.log ERROR | wc -l
```

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

- `<logfile>` — path to a plain-text log file.
- The optional second argument filters lines to the given level and above.

A matching line is any non-empty line that contains the log-level keyword
surrounded by word boundaries — e.g. `" WARN "` anywhere in the line.
The default (no argument) returns every non-empty line.

Output goes to **stdout** (matching lines, oldest first) so the result can
be piped. A one-line summary is written to **stderr**.

Line limit defaults to **25** (configurable by editing `TAIL_LIMIT` at the
top of the script).

## Sample

With `samples/app.log`:

```
$ ./logtail.py samples/app.log ERROR
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
3 line(s) shown (ERROR)
```

## Requirements

- Python 3.6+

## Installation

```bash
# make executable
chmod +x logtail.py

# optional: drop into PATH
cp logtail.py /usr/local/bin/logtail
```

## License

MIT
