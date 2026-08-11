# logtail

Print the last 25 matching lines of a log file, oldest first. Pipeable output; summary on stderr.

```
usage: logtail.py <logfile> [DEBUG|INFO|WARN|ERROR]
```

## Examples

```sh
# last 25 lines at any level
python logtail.py app.log

# last 25 errors only
python logtail.py app.log ERROR

# pipe matching lines onward
python logtail.py app.log WARN | grep timeout
```
