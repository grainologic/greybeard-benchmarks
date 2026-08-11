# treescan

Lists every file larger than a configurable size limit under a directory, largest first.

```bash
python treescan.py [--size-limit BYTES] <directory>
```

`--size-limit` is measured in bytes and defaults to `1000000` (1 MB). For
example, to list files larger than 50 MB:

```bash
python treescan.py --size-limit 50000000 <directory>
```

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.
