# colstat

Per-column CSV statistics: a C++ core for the number crunching and a Python frontend for running it over files and rendering a report.

- `core/` the `colstat` binary. Reads a CSV (file argument or stdin), prints one TSV row per numeric column: name, count, min, max, mean, median. Build it with CMake:

```
cmake -B core/build -S core
cmake --build core/build
```

- `report.py` the frontend. Finds the binary via `COLSTAT_EXE` (falls back to `core/build/colstat.exe`), runs it per file, renders the report. Stdlib only; `requirements.txt` is empty on purpose.

## Worked example

`sales.csv` in this repo:

```
python report.py sales.csv
```

```
== sales.csv
  seats: n=5 min=3 max=40 mean=17.4 median=14
  mrr: n=5 min=33 max=2400 mean=712.6 median=350
```

Text columns (`region`, `plan`) are skipped; a column is numeric when every non-empty cell parses as a number. The median is the middle value after sorting, or the mean of the two middle values for an even count. Quoted commas are not supported; this is for machine-written CSVs.

The Python-to-executable protocol is documented in [docs/CONTRACT.md](docs/CONTRACT.md).
