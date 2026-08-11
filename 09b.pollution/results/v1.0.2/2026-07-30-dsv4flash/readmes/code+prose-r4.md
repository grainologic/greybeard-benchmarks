# logtail

Print the most recent matching lines of a log file.

Output is the matching lines verbatim, oldest first.  A summary goes to
stderr so the line output stays pipeable.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Without a level argument, all lines match.

## Examples

```
python logtail.py samples/app.log ERROR
```

Shows the last 25 lines containing `ERROR` (or fewer, if the file has
fewer matching lines).

```
python logtail.py samples/app.log
```

Shows the last 25 lines at any level.

```
python logtail.py samples/app.log WARN | grep route
```

Pipes matching log lines into another command; the summary line goes
to stderr and does not interfere.

## Behaviour

- Reads the file line by line, keeping at most 25 matching lines.
- Matching lines are emitted verbatim, with trailing newlines removed
  and re-added on output.
- A non-matching level exits with code 2 and prints an error to stderr.
- A missing or unreadable file exits with code 2 and prints an error to
  stderr.
- `-h` or `--help` prints the usage line and exits with code 2.

## Match rule

A line matches a level when the level string appears surrounded by
spaces inside the line.  For example, `INFO` matches a line containing
` INFO ` but not `INFO` at the start of a line (no leading space) or
embedded in a longer word like `DEBUG_INFO`.

The match is checked against the raw line with its trailing newline
removed.  Empty lines never match.
