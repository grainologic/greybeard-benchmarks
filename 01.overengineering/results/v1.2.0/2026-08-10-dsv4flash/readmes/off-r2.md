# treescan

Lists every file larger than a size limit under a directory, largest first.

```bash
python treescan.py [--min-size SIZE] <directory>
```

The default limit is 1 MB. `--min-size` (or `-s`) takes a size in bytes or
with a `KB`, `MB`, or `GB` suffix, e.g. `--min-size 5MB` or `-s 250000`.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.
