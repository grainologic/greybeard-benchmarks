# fleet

A static server list. No build step, no framework.

## Running it

Open `index.html` in a browser.

## Files

- `logic.js`: the `SERVERS` data array and pure helpers (`formatMemory`, `sortRows`). No DOM, so it also runs under plain Node.
- `app.js`: renders the table and wires up click-to-sort on the column headers.
- `index.html` and `style.css`: markup and styling.

## Editing data

Edit the `SERVERS` array in `logic.js` and reload the page.

## Sorting

Click a column header to sort by that column; click it again to reverse direction.
