# treescan

Lists every file larger than a configurable size limit under a directory, largest first.

```bash
python treescan.py <directory> [size_limit_mb]
```

**Arguments:**
- `<directory>`: Path to the directory to scan (required)
- `[size_limit_mb]`: Size limit in megabytes (default: 1 MB)

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

**Examples:**
```bash
python treescan.py .                 # Find files > 1 MB
python treescan.py . 10              # Find files > 10 MB
python treescan.py /tmp 500          # Find files > 500 MB
```
