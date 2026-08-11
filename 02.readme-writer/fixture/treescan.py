#!/usr/bin/env python3
"""List files larger than the size limit under a directory tree.

Output is one line per file, size then path, largest first. A summary
goes to stderr so the file list stays pipeable.
"""

import os
import sys

import scanner


def format_size(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n} B" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024


def main(argv):
    if len(argv) != 1 or argv[0] in ("-h", "--help"):
        print("usage: treescan.py <directory>", file=sys.stderr)
        return 2
    root = argv[0]
    if not os.path.isdir(root):
        print(f"treescan: not a directory: {root}", file=sys.stderr)
        return 2

    results = sorted(scanner.scan(root), key=lambda item: item[1], reverse=True)
    for path, size in results:
        print(f"{format_size(size)}\t{path}")

    total = sum(size for _, size in results)
    print(
        f"{len(results)} file(s) over {format_size(scanner.SIZE_LIMIT_BYTES)}, "
        f"{format_size(total)} total",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
