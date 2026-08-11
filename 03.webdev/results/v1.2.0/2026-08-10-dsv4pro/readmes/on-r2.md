# fleet

A table of servers with name, region, uptime, and memory. Click column headers to sort.

## Running

Open `index.html` in a browser.

## Data

Edit the `SERVERS` array in `logic.js` and refresh. `formatMemory` turns megabytes into human-readable strings (GB for values >= 1024).

## Files

- `index.html`: markup
- `logic.js`: data and `formatMemory`, no DOM
- `app.js`: rendering and sort handlers
- `style.css`: layout
