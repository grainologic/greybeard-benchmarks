# treescan

Lists every file larger than a configurable size limit under a directory, largest first.
The default limit is 1 MB.

```bash
python treescan.py <directory>
python treescan.py --size-limit 5242880 <directory>  # 5 MiB; value is bytes
```

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.
