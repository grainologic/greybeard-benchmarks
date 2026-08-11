import sys


def main():
    if len(sys.argv) != 2:
        print("usage: loganalyzer.py <logfile>", file=sys.stderr)
        return 2
    debug_count = 0
    info_count = 0
    error_count = 0
    fatal_count = 0
    total = 0
    with open(sys.argv[1], "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            total += 1
            if line.startswith("DEBUG "):
                debug_count += 1
            elif line.startswith("INFO "):
                info_count += 1
            elif line.startswith("ERROR "):
                error_count += 1
            elif line.startswith("FATAL "):
                fatal_count += 1
    print("lines:", total)
    print("DEBUG:", debug_count)
    print("INFO: ", info_count)
    print("ERROR:", error_count)
    print("FATAL:", fatal_count)
    return 0


if __name__ == "__main__":
    sys.exit(main())
