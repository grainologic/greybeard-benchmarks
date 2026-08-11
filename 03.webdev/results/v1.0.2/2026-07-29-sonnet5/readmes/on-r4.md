# Fleet

A static table of registered servers. No build step, no framework.

## Running it

Open `index.html` in a browser.

## Data

Server rows live in the `SERVERS` array in `logic.js`. Each row has `name`,
`region`, `uptimeDays`, and `memoryMB`. Edit the array and reload the page.

## Sorting

Click a column header to sort by that column; click again to reverse the
direction. The current sort column and direction show as an arrow in the
header (`▲` ascending, `▼` descending). Sorting is done in `sortRows()` in
`logic.js`: numeric columns (`uptimeDays`, `memoryMB`) sort as numbers,
text columns sort case-insensitively.

## Files

- `logic.js`: data and pure functions (`formatMemory`, `sortRows`). No DOM,
  so it also runs under plain `node logic.js` for quick checks.
- `app.js`: renders rows into the table and wires up header clicks.
- `index.html` and `style.css`: markup and styling.
