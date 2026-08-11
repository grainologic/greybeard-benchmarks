# fleet

A static fleet dashboard: one HTML page, no build step, no dependencies.

## Run

Open `index.html` in a browser.

## Files

- `logic.js` - the `SERVERS` data and pure helpers `formatMemory` and `sortServers`. No DOM in this file, so it also runs under plain node for checks.
- `app.js` - renders rows into the table and handles column sorting.
- `index.html`, `style.css` - the page markup and styling.

## Data

Edit the `SERVERS` array in `logic.js` and refresh. Each server has `name`, `region`, `uptimeDays`, and `memoryMB`.

## Sorting

Click a column header to sort by it; click again to reverse. An arrow marks the active column and direction. Uptime and memory sort numerically, name and region case-insensitively.
