# treescan

Lists every file larger than a configurable size limit under a directory, largest first.

```bash
python treescan.py [<size-limit>] <directory>
```

**Arguments:**
- `size-limit` (optional): Size threshold for reporting files. Defaults to 1 MB. Examples:
  - `500KB` - 500 kilobytes
  - `1.5MB` - 1.5 megabytes
  - `1GB` - 1 gigabyte
  - `1000000` - 1 million bytes (plain number)
- `directory` (required): Root directory to scan

**Output:** One line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

**Examples:**
```bash
# Find files larger than the default 1 MB
python treescan.py .

# Find files larger than 500 KB
python treescan.py 500KB .

# Find files larger than 10 MB
python treescan.py 10MB /home/user/projects
```
