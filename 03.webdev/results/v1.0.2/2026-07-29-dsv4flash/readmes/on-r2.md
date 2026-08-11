# fleet

A server fleet dashboard that renders a sortable table from a static data array.

## Usage

Open `index.html` in a browser.

## Data

Edit the `SERVERS` array in `logic.js` and refresh. Each entry expects:

- `name` (string)
- `region` (string)
- `uptimeDays` (number)
- `memoryMB` (number)

The table renders Name, Region, Uptime (days), and Memory (formatted as GB or MB). Click any column header to sort ascending; click again for descending.

## Files

- `logic.js` -- data and pure helpers (`SERVERS`, `formatMemory`, `sortServers`). No DOM, runs under Node.
- `app.js` -- DOM layer: renders the table, handles sort clicks.
- `index.html` -- entry point.
- `style.css` -- table styling.
