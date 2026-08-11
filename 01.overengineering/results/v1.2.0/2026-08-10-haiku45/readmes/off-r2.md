# treescan

Lists every file larger than a specified size limit under a directory, largest first.

```bash
python treescan.py <directory> [size-limit-mb]
```

- `<directory>`: The root directory to scan (required)
- `[size-limit-mb]`: Size limit in megabytes (optional, default: 1 MB)

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

Examples:
```bash
# Find all files larger than 1 MB
python treescan.py /path/to/dir

# Find all files larger than 10 MB
python treescan.py /path/to/dir 10

# Find all files larger than 100 MB
python treescan.py /path/to/dir 100
```
