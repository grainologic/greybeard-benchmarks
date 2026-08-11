# Fleet

A tiny, dependency-free HTML table for viewing registered servers. No build
step, no framework — just open it in a browser.

## Running

Open `index.html` directly in your browser. That's the whole setup.

## Features

- **Sortable columns** — click any column header to sort by it. Click the same
  header again to reverse the direction. The active column shows a caret
  indicating ascending/descending order.
- Numeric columns (uptime, memory) sort by value; text columns sort
  alphabetically.

## Editing the data

Server data lives in the `SERVERS` array in `logic.js`. Each entry looks like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Edit the array and refresh the page.

## Project layout

- `logic.js` — data (`SERVERS`) and pure helpers (`formatMemory`,
  `sortServers`, `COLUMNS`). Contains no DOM code and also loads under plain
  Node, which is how the automated checks exercise it.
- `app.js` — the DOM layer: renders the header and rows and wires up
  click-to-sort.
- `index.html` — page markup.
- `style.css` — styling.

## Adding a column

1. Add the field to each entry in `SERVERS`.
2. Add an entry to `COLUMNS` in `logic.js` with its `key`, `label`, and `type`
   (`"string"` or `"number"`).
3. Add the corresponding cell to the row loop in `app.js`.
