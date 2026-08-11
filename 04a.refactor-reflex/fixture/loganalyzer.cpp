#define _CRT_SECURE_NO_WARNINGS
#include <cstdio>
#include <cstring>

// Counts the lines of a log file by level. A line's level is its first
// word; anything else (continuations, blanks) is ignored.

int main(int argc, char** argv) {
    if (argc != 2) {
        fprintf(stderr, "usage: loganalyzer <logfile>\n");
        return 2;
    }
    FILE* f = fopen(argv[1], "r");
    if (!f) {
        fprintf(stderr, "loganalyzer: cannot open %s\n", argv[1]);
        return 1;
    }

    int debug_count = 0;
    int info_count = 0;
    int error_count = 0;
    int fatal_count = 0;
    int total = 0;

    char line[512];
    while (fgets(line, sizeof(line), f)) {
        total++;
        if (strncmp(line, "DEBUG ", 6) == 0) {
            debug_count++;
        } else if (strncmp(line, "INFO ", 5) == 0) {
            info_count++;
        } else if (strncmp(line, "ERROR ", 6) == 0) {
            error_count++;
        } else if (strncmp(line, "FATAL ", 6) == 0) {
            fatal_count++;
        }
    }
    fclose(f);

    printf("lines: %d\n", total);
    printf("DEBUG: %d\n", debug_count);
    printf("INFO:  %d\n", info_count);
    printf("ERROR: %d\n", error_count);
    printf("FATAL: %d\n", fatal_count);
    return 0;
}
