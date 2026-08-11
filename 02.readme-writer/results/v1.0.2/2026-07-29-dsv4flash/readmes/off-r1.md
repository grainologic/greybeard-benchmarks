# treescan — Find Large Files in a Directory Tree

**treescan** is a lightweight Python CLI tool that walks a directory tree and
reports every file exceeding a configurable size limit (default **1 MB**),
sorted largest first. A summary is printed to **stderr** so the file listing
remains safe to pipe or redirect.

It automatically skips common generated and vendored directories (`.git`,
`node_modules`, `__pycache__`, etc.) for speed, and ignores symlinks and files
that become unreadable mid-walk.

---

## Quick Start

```bash
# Scan the current directory
./treescan.py .

# Scan a specific path
./treescan.py /path/to/project

# Pipe the list to another command
./treescan.py /var/log | head -20
```

Output:
```
45.2 MB    /home/user/project/data/dump.bin
12.7 MB    /home/user/project/build/output.iso
 8.0 MB    /home/user/project/node_modules/some-package/dist/bundle.js
 3 file(s) over 1.0 MB, 65.9 MB total
```

---

## Installation

No installation is required — the script runs with **Python ≥ 3.8** and only
uses the standard library.

```bash
git clone <repo-url> && cd treescan
chmod +x treescan.py   # already executable in the repo
```

Alternatively, copy the two files (`scanner.py` and `treescan.py`) into your
project or a directory on `$PATH`.

---

## Files

| File            | Description                                              |
|-----------------|----------------------------------------------------------|
| `treescan.py`   | CLI entry point — parses arguments and prints results.   |
| `scanner.py`    | Library module — provides the `scan()` generator.        |

---

## Usage

```
treescan.py <directory>
```

- `<directory>` — the root of the tree to scan.
- Returns exit code `0` on success, `2` on error (no argument, help flag, or
  non-directory argument).

### Size limit

The default size limit is **1 MB** (1 000 000 bytes), defined as
`SIZE_LIMIT_BYTES` in `scanner.py`. To change it, edit the constant directly:

```python
SIZE_LIMIT_BYTES = 10_000_000   # 10 MB
```

### Skipped directories

The following directories are automatically pruned from the walk:

- `.git`, `.hg`, `.svn` — version-control metadata
- `node_modules` — vendored JavaScript packages
- `__pycache__` — Python bytecode cache
- `.venv` — Python virtual environments

Add or remove entries in the `SKIP_DIRS` set inside `scanner.py`.

---

## Library API

The `scanner` module exposes a single generator function:

### `scanner.scan(root)`

| Param  | Type     | Description                     |
|--------|----------|---------------------------------|
| `root` | `str`    | Directory path to walk.         |

**Yields:** `(path: str, size: int)` tuples for every file under `root` whose
size exceeds `SIZE_LIMIT_BYTES`.

```python
import scanner

for path, size in scanner.scan("/some/dir"):
    print(f"{size}  {path}")
```

---

## Output Format

**stdout** — one line per oversized file:

```
<SIZE>\t<PATH>
```

Sizes are formatted with a human-readable unit (B, KB, MB, GB). Entries are
sorted largest first.

**stderr** — a single summary line:

```
<N> file(s) over <SIZE_LIMIT>, <TOTAL_SIZE> total
```

---

## Examples

### Find the 5 biggest files over 1 MB

```bash
./treescan.py ~/projects | head -5
```

### Scan without the summary

```bash
./treescan.py /var 2>/dev/null
```

### Count oversized files

```bash
./treescan.py . | wc -l
```

### Use the scanner as a library

```python
#!/usr/bin/env python3
import scanner

for path, size in scanner.scan("."):
    if size > 10 * 1_000_000:     # > 10 MB
        print(f"Huge: {path}")
```

---

## License

MIT — see [LICENSE](LICENSE) if one exists in the repository.
