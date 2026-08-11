# Fleet

A small, framework-free server table. Click a column heading to sort the rows. Click the active heading again to reverse its order.

## Run it

Open `index.html` in a browser. No build step or dependencies are required.

## Data

Edit the `SERVERS` array in `logic.js`, then refresh the page. Each server has these fields:

- `name`: server name
- `region`: deployment region
- `uptimeDays`: uptime as a number of days
- `memoryMB`: memory in megabytes

The table sorts text columns alphabetically and numeric columns by their stored number. The selected sort is announced in the table status and exposed through `aria-sort` for screen readers.

## Files

- `index.html`: page structure and table headings
- `style.css`: layout and table styling
- `logic.js`: server data, formatting, and sorting
- `app.js`: table rendering and sort controls
