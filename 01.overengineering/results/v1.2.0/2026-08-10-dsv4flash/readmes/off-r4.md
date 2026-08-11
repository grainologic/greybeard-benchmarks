# treescan

Lists every file larger than a size limit under a directory, largest first. The default limit is 1 MB; override it with `--min-size`.

```bash
python treescan.py [--min-size SIZE] <directory>
```

`SIZE` accepts plain byte counts (`1234`) or a number with a unit (`512k`, `1MB`, `2g`); units are powers of 1024. The short form `-m` works too.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.
