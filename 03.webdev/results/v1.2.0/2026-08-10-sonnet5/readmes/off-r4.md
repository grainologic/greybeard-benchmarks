# fleet

A tiny, dependency-free dashboard for viewing your server fleet at a glance.
No build step, no framework — just HTML, CSS, and vanilla JS.

## Features

- Sortable columns — click any column header to sort by it, click again to
  reverse the order. The active column and sort direction are shown with an
  arrow indicator.
- Clean, readable table styling (zebra striping, hover highlight, rounded
  container).
- No dependencies, no build step, no bundler — open it and go.

## Getting Started

Open `index.html` in your browser. That's it.

## Project Structure

- `index.html` — page markup, including the table headers with `data-key`
  attributes used for sorting.
- `style.css` — table and page styling.
- `logic.js` — the `SERVERS` data array and pure helper functions
  (`formatMemory`, `sortServers`, `compareValues`). This file has no DOM
  dependencies and also runs under plain Node, which is how it's exercised
  by checks.
- `app.js` — the DOM layer: renders rows into the table and wires up the
  click-to-sort behavior on column headers. Loaded after `logic.js`.

## Updating the Data

Server data lives in `logic.js` — edit the `SERVERS` array and refresh the
page. Each entry looks like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

## Sorting Behavior

Sorting is handled by `sortServers(rows, key, direction)` in `logic.js`,
which does a simple locale-aware string/number comparison depending on the
column. Clicking a header:

1. Sorts ascending by that column if it wasn't already the active sort.
2. Toggles to descending if you click the same header again.

## Contributing

PRs welcome — keep `logic.js` DOM-free so it stays testable under Node.
