# logtail

Print the last matching lines of a log file, oldest first.

## Usage

```
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Output goes to stdout. A line count and filter label go to stderr so the output stays pipeable.

## Behaviour

- Reads the file line by line; keeps at most 25 matching lines.
- Matching is a substring check against `" <level> "`, so `INFO` in `[INFO]` or `INFO:` is a miss.
- Lines are emitted in file order (oldest first).
- Non-UTF-8 bytes are replaced (not rejected).

## Exit codes

| Code | Meaning |
|------|---------|
| 0    | Success |
| 2    | Bad args, bad level, or file not found |

## Examples

```
python logtail.py samples/app.log ERROR
python logtail.py samples/app.log WARN
python logtail.py samples/app.log
```

All examples use the included `samples/app.log`.
