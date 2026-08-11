# Fleet

A single-page table of registered servers. No build step, no dependencies.

## Running

Open `index.html` in a browser.

## Data

Server rows live in the `SERVERS` array in `logic.js`. Edit it and reload the page.

## Sorting

Click a column header to sort by it; click the same header again to reverse the
order. An arrow marks the active column. Uptime and Memory sort by their numeric
values (Memory by `memoryMB`, not the displayed "32 GB" text).

## Layout

- `index.html`: page structure and the table header.
- `logic.js`: the `SERVERS` data and pure helpers (`formatMemory`, `compare`); runs under Node too.
- `app.js`: renders rows and wires up header-click sorting.
- `style.css`: styling.
