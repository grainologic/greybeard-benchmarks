# treescan

Lists every file larger than a configurable size under a directory, largest first. The default limit is 1 MB.

```bash
python treescan.py <directory>
python treescan.py --limit 10MB <directory>
```

The limit accepts a byte count or a size with a decimal (`KB`, `MB`, `GB`, `TB`) or binary (`KiB`, `MiB`, `GiB`, `TiB`) unit. `--size-limit` and `-l` are aliases for `--limit`.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.
