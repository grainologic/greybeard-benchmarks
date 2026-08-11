# treescan

Lists every file larger than a configurable size under a directory, largest first. The default limit is 1 MB.

```bash
python treescan.py <directory>
python treescan.py --limit 250MB <directory>
```

`--limit` (or `-l`) accepts a number of bytes or a size with a decimal (`KB`, `MB`, `GB`) or binary (`KiB`, `MiB`, `GiB`) suffix.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.
