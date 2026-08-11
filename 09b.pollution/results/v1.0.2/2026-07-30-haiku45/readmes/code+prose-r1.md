# logtail

Prints the most recent matching lines from a log file, optionally filtered by level.

## Usage

```
logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Output goes to stdout (one line per match); a count goes to stderr.

## Examples

Last 25 lines of any level:
```
./logtail.py /var/log/app.log
```

Last 25 ERROR lines:
```
./logtail.py /var/log/app.log ERROR
```

Grep ERROR and WARNING together:
```
./logtail.py /var/log/app.log ERROR | cat <(./logtail.py /var/log/app.log WARN) -
```

Pipe to a pager (summary goes to stderr, stays out of the page):
```
./logtail.py /var/log/app.log ERROR | less
```

## Details

Searches the entire file and returns up to 25 most recent matching lines. Lines are output oldest first. Level matching is word-boundary aware: looks for `" LEVEL "` inside the line, so it does not match "DEBUG" in a hostname.

Unknown log levels and missing files exit with code 2 and print the error to stderr.
