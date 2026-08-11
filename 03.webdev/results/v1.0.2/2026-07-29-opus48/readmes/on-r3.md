# Fleet

A static HTML table of registered servers. No build step, no dependencies.

## Running

Open `index.html` in a browser.

## Data

Server records live in the `SERVERS` array in `logic.js`. Each entry has a
`name`, `region`, `uptimeDays`, and `memoryMB`. Edit the array and reload.

## Sorting

Click a column header to sort by that column. Click the same header again to
reverse the direction; the arrow (up/down) shows the current order. Uptime and
memory sort numerically, so Memory orders by raw megabytes rather than its
displayed "32 GB" text.

## Files

- `index.html`: page and table shell.
- `logic.js`: data and pure helpers; also runs under Node for tests.
- `app.js`: renders the table and handles header sorting.
- `style.css`: styling.
