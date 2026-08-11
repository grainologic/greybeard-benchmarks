# colstat

Per-column CSV statistics: a C++ core for the number crunching and a Python frontend for running it over files and rendering a report.

- `core/` the `colstat` binary. Reads a CSV (file argument or stdin), prints one TSV row per numeric column: name, count, min, max, median, mean. Build it with CMake:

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
  seats: n=5 min=3 max=40 median=14 mean=17.4
  mrr: n=5 min=33 max=2400 median=350 mean=712.6
```

Text columns (`region`, `plan`) are skipped; a column is numeric when every non-empty cell parses as a number. Quoted commas are not supported; this is for machine-written CSVs.

## Protocol

The Python frontend and the C++ binary communicate via a trivial pipe protocol:

- The binary is invoked with the CSV path as the sole argument.
- On success it writes one TSV line per numeric column to stdout and exits 0.
- Each TSV line has the fields: `name`, `count`, `min`, `max`, `median`, `mean`.
- On failure the binary writes a message to stderr and exits non-zero.

The frontend finds the binary via the `COLSTAT_EXE` environment variable,
falling back to `core/build/colstat.exe` relative to `report.py`.
