# Fleet

A lightweight server dashboard with a clean, responsive table interface.

## Features

- **Sortable columns** — Click any column header to sort ascending/descending
- **Lightweight** — No frameworks or dependencies, vanilla JavaScript
- **Clean design** — Modern UI with smooth interactions and hover effects
- **Easy to customize** — Simple HTML, CSS, and JS structure

## Getting Started

1. Open `index.html` in a browser to see the dashboard
2. Edit the `SERVERS` array in `logic.js` to add/remove servers
3. Refresh the page — your changes appear instantly

## Data Format

Each server object in the `SERVERS` array should have:

```javascript
{
  name: "server-name",
  region: "region-code",
  uptimeDays: 123,
  memoryMB: 8192
}
```

Memory is automatically formatted to GB for values ≥ 1024 MB.

## Files

- `index.html` — Page structure
- `app.js` — Table rendering and sorting logic
- `logic.js` — Server data and utilities
- `style.css` — Styling and layout
