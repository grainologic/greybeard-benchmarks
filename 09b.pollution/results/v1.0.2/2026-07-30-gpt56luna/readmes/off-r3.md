# logtail

`logtail.py` prints the most recent matching lines from a log file. It is a small, dependency-free command-line tool intended for quickly inspecting the end of structured application logs.

By default, it prints the last 25 non-empty lines. You can optionally restrict the output to one of the supported log levels: `DEBUG`, `INFO`, `WARN`, or `ERROR`.

## Requirements

- Python 3
- No third-party dependencies

## Usage

```text
python logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

On Unix-like systems, the script can also be run directly:

```sh
./logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

### Examples

Show the last 25 non-empty lines at any level:

```sh
python logtail.py samples/app.log
```

Show only the most recent `ERROR` lines:

```sh
python logtail.py samples/app.log ERROR
```

Because the matching lines are written to standard output, they can be piped to another command:

```sh
python logtail.py samples/app.log WARN | less
```

The summary is written to standard error, so it does not become part of the piped log output:

```text
7 line(s) shown (any level)
```

## Behavior

- Results are printed oldest first, while retaining only the final 25 matching lines in the file.
- Blank lines are ignored.
- Matching is based on a level token surrounded by spaces. For example, a line containing ` INFO ` matches `INFO`.
- Files are read as UTF-8; undecodable bytes are replaced rather than causing a read failure.
- The tool reads the file once and exits; it does not continuously follow a growing log.
- A valid invocation returns exit code `0`.
- Invalid arguments, unsupported levels, and paths that are not regular files return exit code `2` and print an error to standard error.

## Sample data

The repository includes [`samples/app.log`](samples/app.log), which can be used to try the commands above.

## License

No license has been specified for this project.
