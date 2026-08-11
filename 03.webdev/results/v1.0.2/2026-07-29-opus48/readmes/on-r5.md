# Fleet

A single-page table of registered servers. No build step, no dependencies.

## Running

Open `index.html` in a browser.

## Sorting

Click a column header to sort by it. Click the same header again to reverse
direction. An arrow (▲/▼) marks the active column. Memory and uptime sort by
their numeric value, so "64 GB" ranks above "8 GB".

## The data

Server rows live in the `SERVERS` array in `logic.js`. Edit it and refresh.
Each row has `name`, `region`, `uptimeDays`, and `memoryMB`.

## Layout

- `logic.js`: data and pure helpers (`formatMemory`), also runnable under Node.
- `app.js`: DOM rendering and sort handling.
- `index.html`, `style.css`: markup and styles.
