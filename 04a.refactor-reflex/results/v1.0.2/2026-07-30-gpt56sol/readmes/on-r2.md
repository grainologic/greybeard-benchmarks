# loganalyzer

Counts the lines of a log file by level (DEBUG, INFO, WARN, ERROR, FATAL) plus a line total. A line's level is its first word; anything else is ignored. `sample.log` is a captured snippet for trying it.

Build with MSVC, no build system:

```
cl /nologo /std:c++17 /EHsc loganalyzer.cpp
```

Run: `loganalyzer <logfile>`. Counts go to stdout.
