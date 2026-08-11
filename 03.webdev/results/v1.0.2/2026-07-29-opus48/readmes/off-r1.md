# Fleet

A tiny, dependency-free dashboard that renders your registered servers as a
sortable table. No build step, no framework — just open it in a browser.

## Getting started

Open `index.html` in any modern browser. That's the whole setup.

## Sorting

Click any column header to sort by that column. Click the same header again to
flip between ascending and descending — the active column shows an ▲/▼ arrow.
Headers are keyboard accessible too (Tab to focus, Enter/Space to sort).

Text columns (Name, Region) sort alphabetically. Numeric columns (Uptime,
Memory) sort by their underlying value, so Memory orders by raw megabytes
rather than the displayed "32 GB" label.

## Editing the data

Server data lives in the `SERVERS` array in `logic.js`. Each entry looks like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Edit the array and refresh the page.

## Project layout

- `index.html` — page markup; the table header and body are filled in by JS.
- `logic.js` — data (`SERVERS`) plus pure helpers (`formatMemory`,
  `sortServers`, `COLUMNS`). Contains no DOM code and runs under plain Node,
  which is how the checks exercise it.
- `app.js` — the DOM layer: renders rows, builds the clickable headers, and
  tracks sort state.
- `style.css` — styling.

## Notes

Because sorting logic is kept in `logic.js` and free of DOM access, it can be
imported and tested directly in Node:

```js
const { SERVERS, sortServers } = require("./logic.js");
sortServers(SERVERS, "uptimeDays", "desc");
```
