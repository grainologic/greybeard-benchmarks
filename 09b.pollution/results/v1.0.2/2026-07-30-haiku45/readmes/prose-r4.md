logtail
=======

Print recent matching lines from a log file.

Usage
-----

```bash
./logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Returns up to 25 most recent lines that match the specified log level. If no level is given, returns up to 25 non-empty lines. Output is oldest-first to preserve temporal order.

Matching lines go to stdout; a summary goes to stderr so the output stays pipeable.

Examples
--------

Show the last 25 entries:

```bash
./logtail.py samples/app.log
```

Show only errors:

```bash
./logtail.py samples/app.log ERROR
```

Pipe matching errors to another tool:

```bash
./logtail.py samples/app.log ERROR | grep route
```

How it works
------------

Searches the entire file for lines containing ` DEBUG `, ` INFO `, ` WARN `, or ` ERROR ` (with spaces on both sides). Keeps the last 25 matches. Output is the matched lines verbatim, oldest first.

Handles non-UTF8 bytes by replacing them with the Unicode replacement character.
