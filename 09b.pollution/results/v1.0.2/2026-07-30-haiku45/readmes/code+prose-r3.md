# logtail

Print the most recent matching lines of a log file, optionally filtered by level.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Extract the last 25 matching lines from a log file, with optional filtering by level. Output goes to stdout, summary to stderr.

### Examples

Show the last 25 lines of any level:
```
./logtail.py samples/app.log
```

Show the last 25 ERROR lines:
```
./logtail.py samples/app.log ERROR
```

Show the last 25 WARN or higher severity:
```
./logtail.py samples/app.log WARN
```

## Behavior

- Reads the entire file, keeping the last 25 matching lines in memory.
- Decodes UTF-8 with `errors="replace"` to handle partial or corrupted bytes.
- Blank lines are skipped; only non-empty lines are counted toward the limit.
- Matching is substring-based: the filter text must appear as a complete word in brackets (e.g., ` WARN `) to match.
- Output is oldest to newest, so the most recent line appears last.
- Summary (line count and level) goes to stderr, so stdout remains pipeable.

## Exit codes

- 0 on success
- 2 on usage error, invalid level, or file not found

## Encoding

Reads as UTF-8. If the file contains invalid UTF-8 sequences, they are replaced with the Unicode replacement character instead of failing.
