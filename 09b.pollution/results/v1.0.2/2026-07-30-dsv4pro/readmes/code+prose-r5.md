# logtail

Print the last 25 matching lines of a log file, oldest first. Lines are
written to stdout verbatim; a summary line goes to stderr.

    usage: logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]

If no level is given, all non-empty lines are returned. Blank lines are
skipped.

## Examples

Show the latest errors:

    $ python logtail.py samples/app.log ERROR
    2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
    2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
    2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
    3 line(s) shown (ERROR)

Pipe matching lines through `grep` or `jq` without interference:

    $ python logtail.py samples/app.log WARN | grep upstream
    $ python logtail.py samples/app.log ERROR | while read ln; do …; done

## Notes

The level keyword is matched as a whole word: `INFO` does not match
`WARNINFO`. The script streams the file line by line and keeps the last
25 matches in memory; it does not load the whole file at once.
