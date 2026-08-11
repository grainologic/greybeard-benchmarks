# Fleet

A tiny, dependency-free dashboard that renders your registered servers as a
sortable table. No build step, no framework — just open it in a browser.

## Getting started

Open `index.html` in a browser. That's the whole setup.

## Usage

- **Sort by any column** — click a column header to sort by it. Click the same
  header again to reverse the direction. Text columns (Name, Region) sort
  alphabetically; numeric columns (Uptime, Memory) sort numerically. An arrow
  (▲/▼) marks the active column and direction.
- Headers are keyboard accessible: tab to a header and press Enter or Space to
  sort.

## Editing the data

Server data lives in the `SERVERS` array in `logic.js`. Each entry looks like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Edit the array and refresh the page.

## Project layout

- `index.html` — page markup; the table header and body are populated by JS.
- `logic.js` — data and pure helpers (`SERVERS`, `COLUMNS`, `formatMemory`,
  `sortServers`). Contains no DOM code and also runs under plain Node, which is
  how the checks exercise it.
- `app.js` — the DOM layer: builds the header, renders rows, and wires up
  click/keyboard sorting.
- `style.css` — styling.

## Notes

`logic.js` exports its helpers via `module.exports` when run under Node, so the
sorting and formatting logic can be tested without a browser.
