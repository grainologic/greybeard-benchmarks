# treescan

Quickly find the largest files in a directory tree.

`treescan` walks a directory and lists every file larger than **1 MB**, sorted from largest to smallest. It prints one line per file (`size<TAB>path`) to stdout so the output is pipeable, and writes a short summary to stderr.

## Why?

Hard drive filling up? Need to find what's eating your disk space? `treescan` gives you a fast, noise-free answer — no config files, no complex flags, just point it at a directory.

## Usage

```bash
./treescan.py <directory>
```

### Example

```bash
$ ./treescan.py ~/projects
2.5 MB   /home/user/projects/data.csv
1.8 MB   /home/user/projects/assets/hero.png
1.2 MB   /home/user/projects/vendor/libfoo.so
3 file(s) over 1.0 MB, 5.5 MB total
```

Pipe the results anywhere:

```bash
./treescan.py ~/downloads | head -10          # top 10 space hogs
./treescan.py ~/downloads | grep .mp4         # filter by extension
```

## Skipped directories

To keep things fast, these directories are never entered:

- `.git`, `.hg`, `.svn` — version control
- `node_modules` — JavaScript dependencies
- `__pycache__` — Python bytecode cache
- `.venv` — Python virtual environments

Symlinks are also skipped.

## Customising the size threshold

The default threshold is **1 MB** (`1_000_000` bytes). To change it, edit `SIZE_LIMIT_BYTES` at the top of `scanner.py`.

## Requirements

Python 3.6 or newer. No dependencies beyond the standard library.

## Files

| File | Purpose |
|---|---|
| `treescan.py` | CLI entry point — argument parsing, sorting, output formatting |
| `scanner.py` | Core logic — directory walking, file filtering, size threshold |
