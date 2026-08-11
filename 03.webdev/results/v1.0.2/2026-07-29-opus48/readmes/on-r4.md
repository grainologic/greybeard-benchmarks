# Fleet

A static table of registered servers. No framework, no build step.

## Run

Open `index.html` in a browser.

## Data

Server rows live in the `SERVERS` array in `logic.js`. Edit it and refresh.
Each row has `name`, `region`, `uptimeDays`, and `memoryMB`.

## Sorting

Click a column header to sort by it; click the same header again to reverse
the direction. Uptime and memory sort by their numeric value, so `64 GB`
orders above `8 GB`. The active column shows an arrow.

## Files

- `index.html`: page and table markup
- `logic.js`: data and pure helpers (`formatMemory`, `sortRows`); also loads under node
- `app.js`: renders rows and wires up header sorting
- `style.css`: styling
