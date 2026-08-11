# fleet

A tiny, dependency-free dashboard that renders a table of servers from a
plain JS data file. No build step, no framework — open the HTML file and
it works.

## Features

- Renders server data (name, region, uptime, memory) into a table
- Click any column header to sort by it; click again to reverse the
  direction. The active column shows an arrow (▲/▼) indicating sort order
- Keyboard accessible: headers are focusable and can be sorted with
  Enter/Space
- Sorting logic is plain, pure JS (`sortRows` in `logic.js`) with no DOM
  dependency, so it can be run and tested under Node as well as in the
  browser

## Getting started

Just open `index.html` in a browser. There's nothing to install or build.

## Project layout

- `index.html` — page markup and table skeleton
- `logic.js` — data (`SERVERS`) and pure helpers (`formatMemory`,
  `sortRows`, `compareValues`); has no DOM dependency, so it also loads
  under plain Node (e.g. for quick checks in a REPL)
- `app.js` — DOM layer: renders rows into the table and wires up
  click/keyboard sorting on the column headers
- `style.css` — table and page styling

## Updating the data

Server data lives in the `SERVERS` array in `logic.js`. Edit it and
refresh the page — each entry looks like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

## Adding a column

1. Add a `<th data-key="yourField">` to the header row in `index.html`.
   The `data-key` must match the property name on each server object.
2. Add the corresponding cell to the row-building loop in
   `renderRows()` in `app.js`.

Sorting works automatically for any column with a `data-key` — numeric
fields sort numerically, everything else sorts as case-insensitive text.
