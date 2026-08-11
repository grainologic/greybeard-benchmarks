# treescan

Lists every file larger than 1 MB under a directory, largest first. The
threshold can be changed with `--limit`; values are bytes by default and may
use the `B`, `KB`, `MB`, or `GB` suffixes.

```bash
python treescan.py <directory>
python treescan.py --limit 500KB <directory>
```

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.
