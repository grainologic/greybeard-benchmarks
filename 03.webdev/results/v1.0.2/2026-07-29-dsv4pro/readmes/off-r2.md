# Fleet

A compact, sortable server dashboard. Open `index.html` in a browser and click any column header to sort the table.

## Features

- Click column headers to sort (ascending / descending)
- Memory values auto-formatted (MB → GB)
- Pure HTML/CSS/JS — no build step, no dependencies

## Data

Server entries live in `logic.js`. Edit the `SERVERS` array and refresh to see changes. The file also runs under Node for testing.

## File layout

| File | Purpose |
|------|---------|
| `index.html` | Page structure |
| `style.css` | Visual styles |
| `logic.js` | Data and pure helpers (no DOM) |
| `app.js` | DOM rendering and sort behaviour |
