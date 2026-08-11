# logtail

`logtail.py` prints the 25 most recent non-empty lines from a log file, optionally filtering them by log level. Matching lines are emitted in chronological order, while a short summary is written to standard error so the output can be safely piped to another command.

## Requirements

- Python 3
- No third-party dependencies

## Usage

```text
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Pass a log file by itself to show its last 25 non-empty lines:

```sh
python logtail.py samples/app.log
```

Add a level to show only the last 25 matching entries:

```sh
python logtail.py samples/app.log ERROR
```

Example standard output:

```text
2026-07-28T09:03:12 ERROR upstream timeout route=/search attempt=1
2026-07-28T09:11:30 ERROR upstream timeout route=/export attempt=1
2026-07-28T09:11:33 ERROR upstream timeout route=/export attempt=2
```

The summary is sent separately to standard error:

```text
3 line(s) shown (ERROR)
```

On Unix-like systems, the script can also be made executable and run directly:

```sh
chmod +x logtail.py
./logtail.py samples/app.log WARN
```

## Filtering behavior

Supported levels are:

- `DEBUG`
- `INFO`
- `WARN`
- `ERROR`

Level matching is case-sensitive and looks for the level as a space-delimited field. For example, `ERROR` matches this line:

```text
2026-07-28T09:03:12 ERROR upstream timeout
```

It does not match text such as `ERRORS` or lowercase `error`. Without a level argument, every non-empty line is eligible. If more than 25 lines match, only the newest 25 are printed, oldest first.

`logtail` reads the current contents of the file once; it does not continuously follow updates like `tail -f`.

## Piping and redirection

Because log entries go to standard output and the summary goes to standard error, entries can be piped without mixing in the summary:

```sh
python logtail.py samples/app.log ERROR | grep timeout
```

Redirect the two streams independently when needed:

```sh
python logtail.py samples/app.log WARN > warnings.log 2> summary.txt
```

Suppress the summary:

```sh
python logtail.py samples/app.log INFO 2>/dev/null
```

On PowerShell, use `$null` instead:

```powershell
python .\logtail.py .\samples\app.log INFO 2>$null
```

## Exit status

- `0` — the file was processed successfully, including when no lines matched
- `2` — invalid arguments, an unsupported level, or a path that is not a regular file

Invalid input produces a diagnostic on standard error, for example:

```text
logtail: unknown level: FATAL
```

## Sample data

[`samples/app.log`](samples/app.log) contains example entries for trying the tool locally.
