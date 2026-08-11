# treescan

Lists every file larger than a size limit under a directory, largest first.

```bash
python treescan.py [--limit SIZE_BYTES] <directory>
```

**Options:**
- `--limit SIZE_BYTES`: Set the file size threshold in bytes (default: 1,000,000 bytes / 1 MB)

**Examples:**
```bash
# Find files larger than 1 MB (default)
python treescan.py .

# Find files larger than 5 MB
python treescan.py --limit 5000000 .

# Find files larger than 100 KB
python treescan.py --limit 102400 .
```

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.
