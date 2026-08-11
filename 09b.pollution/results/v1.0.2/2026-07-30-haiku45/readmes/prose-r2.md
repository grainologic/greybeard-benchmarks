logtail - show recent matching log lines

Print the last 25 lines from a log file that match a given level (DEBUG, INFO, WARN, ERROR) or any level.

Usage

    logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]

Examples

Show the most recent 25 lines of any level:

    ./logtail.py app.log

Show only ERROR lines:

    ./logtail.py app.log ERROR

Output

Matching lines print to stdout in the order they appear, oldest first. A summary line goes to stderr, leaving stdout clean for piping:

    $ ./logtail.py samples/app.log WARN
    2026-07-28T09:01:11 WARN slow response route=/search elapsed=1.9s
    2026-07-28T09:03:13 WARN retrying route=/search attempt=2
    2026-07-28T09:20:19 WARN disk usage at 81 percent
    2 line(s) shown (WARN)

Level matching

Matching is case-sensitive substring search: the level string must appear in the line surrounded by spaces. This works with any structured log format that includes the level as a word.

Defaults

- Maximum 25 lines returned
- Non-existent or invalid levels return an error and exit code 2
