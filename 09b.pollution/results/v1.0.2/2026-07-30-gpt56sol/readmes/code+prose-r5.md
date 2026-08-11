# logtail

`logtail.py` prints the 25 most recent non-empty lines from a log file. An optional level filter accepts `DEBUG`, `INFO`, `WARN`, or `ERROR`.

Matching lines go to standard output in their original order. A count goes to standard error, which keeps standard output suitable for pipes.

## Requirements

Python 3.6 or later. The script uses only the Python standard library.

## Usage

```text
python3 logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

Show the last 25 non-empty lines at any level:

```sh
python3 logtail.py samples/app.log
```

Show the last 25 error lines:

```sh
python3 logtail.py samples/app.log ERROR
```

Pipe matching lines while keeping the summary visible in the terminal:

```sh
python3 logtail.py samples/app.log WARN | grep route=
```

To discard the summary, redirect standard error:

```sh
python3 logtail.py samples/app.log ERROR 2>/dev/null
```

On systems that honor executable scripts, you can also run:

```sh
chmod +x logtail.py
./logtail.py samples/app.log ERROR
```

## Filtering

The level must appear as a space-delimited token. For example, `ERROR request failed` and `2026-07-28 ERROR timeout` match `ERROR`; `ERROR_CODE` does not.

The tool reads the file once and exits. It is a recent-lines query, not a live log follower. Input is decoded as UTF-8, with invalid byte sequences replaced in the output.

## Exit status

- `0`: output completed
- `2`: invalid arguments, an unknown level, or a path that is not a file
