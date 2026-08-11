# treescan

Lists every file larger than a configurable limit under a directory, largest first.
The default limit is 1,000,000 bytes (1 MB).

```bash
python treescan.py <directory>
python treescan.py --size-limit 52428800 <directory>
```

`--size-limit` accepts a non-negative number of bytes. The threshold is
exclusive: a file must be larger than the configured limit to be listed.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.
