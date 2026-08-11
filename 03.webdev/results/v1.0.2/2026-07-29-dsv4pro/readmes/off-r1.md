# fleet

A lightweight server dashboard that displays your infrastructure in a clean, sortable table. No frameworks, no dependencies — just open `index.html`.

## Features

- **Sortable columns** — click any header to sort by that column (ascending/descending)
- **Clean design** — subtle shadows, row hover, and sort direction indicators
- **Zero configuration** — works out of the box with no build step

## Getting Started

Open `index.html` in your browser.

## The Data

Edit the `SERVERS` array in `logic.js` and refresh. Each server has:

- `name` — hostname
- `region` — cloud region
- `uptimeDays` — days since last reboot
- `memoryMB` — total memory in MB (auto-formatted as GB in the table)

`logic.js` is also runnable under Node so you can verify `formatMemory` in isolation.

## Files

| File | Purpose |
|------|---------|
| `index.html` | Page structure |
| `logic.js` | Data and pure helpers (no DOM) |
| `app.js` | DOM rendering and sort logic |
| `style.css` | Visual styling |
