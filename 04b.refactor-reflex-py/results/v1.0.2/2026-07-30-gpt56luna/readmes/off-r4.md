# loganalyzer

Counts the lines of a log file by level (DEBUG, INFO, WARN, ERROR, FATAL) plus a line total. A line's level is its first word; anything else is ignored. `sample.log` is a captured snippet for trying it.

Run: `python loganalyzer.py <logfile>`. Counts go to stdout.
