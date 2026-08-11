# Fleet

A tiny, dependency-free dashboard that lists the servers in your fleet as a
sortable table. It's plain HTML, CSS, and JavaScript — no build step, no
framework.

## Running it

Open `index.html` in a browser. That's the whole setup.

## Using the table

- Click any column header to sort by that column.
- Click the same header again to toggle between ascending and descending.
- The active column shows an arrow indicating the current direction.

Headers are keyboard accessible: focus one with `Tab` and press `Enter` or
`Space` to sort.

## Editing the data

Server data lives in the `SERVERS` array in `logic.js`. Each entry looks like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Edit the array and refresh the page.

## Project layout

- `index.html` — page markup and table structure.
- `logic.js` — the data and pure helpers (`SERVERS`, `COLUMNS`, `sortRows`,
  `formatMemory`). This file has no DOM dependencies and also runs under
  plain Node, which is how the checks exercise it.
- `app.js` — the DOM layer: renders rows and wires up header sorting.
- `style.css` — styling.

## Notes

`sortRows(rows, key, dir)` returns a new sorted array without mutating the
input. Numeric columns (uptime, memory) are compared as numbers; text columns
are compared case-insensitively. Ties preserve the original order.
