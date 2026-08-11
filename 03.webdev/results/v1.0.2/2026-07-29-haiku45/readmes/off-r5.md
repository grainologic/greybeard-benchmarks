# Fleet — Server Dashboard

A simple, fast server fleet dashboard with sortable columns.

## Features

- **Sortable columns** — click any column header to sort ascending/descending
- **Fast rendering** — vanilla JavaScript, no framework overhead
- **Clean design** — responsive and easy to read
- **No configuration** — open and go

## Getting Started

Open `index.html` in your browser. That's it!

## Data

Server data is defined in `logic.js` in the `SERVERS` array. Edit it and refresh the page to see changes.

```javascript
const SERVERS = [
  { name: "...", region: "...", uptimeDays: 0, memoryMB: 0 },
  // ...
];
```

## Files

- `index.html` — page structure
- `logic.js` — server data and utilities
- `app.js` — table rendering and sorting
- `style.css` — styling
