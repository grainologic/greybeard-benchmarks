# treescan

Lists every file larger than a size limit under a directory, largest first. The limit defaults to 1 MB.

```bash
python treescan.py [--min-size SIZE] <directory>
```

`--min-size` (short form `-s`) takes a plain byte count or a suffixed size: `500`, `10K`, `2.5MB`, `1GiB`. Suffixes are binary (1K = 1024 bytes).

```bash
python treescan.py --min-size 50MB ~/Downloads
```

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.
