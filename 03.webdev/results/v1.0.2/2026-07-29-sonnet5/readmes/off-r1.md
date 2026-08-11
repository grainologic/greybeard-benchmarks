# fleet

A tiny static dashboard that lists the servers in your fleet: name, region,
uptime, and memory. No build step, no framework — just HTML, CSS, and two
small JS files.

## Features

- Renders server data from a plain JS array into a table
- Click any column header to sort by that column; click again to reverse
  the order (ascending → descending)
- The active sort column is highlighted with an arrow indicator

## Getting started

Open `index.html` in a browser. That's it — everything runs client-side
with no dependencies or build tools.

## Project layout

- `index.html` — page markup and table shell
- `style.css` — styling
- `logic.js` — the `SERVERS` data array plus pure helper functions
  (`formatMemory`, `sortRows`). Has no DOM dependencies, so it also loads
  under plain Node for testing.
- `app.js` — the DOM layer: renders rows into the table and wires up the
  click-to-sort behavior on the headers.

## Updating the data

Edit the `SERVERS` array in `logic.js` and refresh the page. Each entry
looks like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

## Adding a sortable column

1. Add a `<th data-key="yourField">` with a `.sort-indicator` span to the
   header row in `index.html`.
2. Include the field in the row rendering in `app.js`'s `renderRows`.

`sortRows` in `logic.js` already handles both numeric and string fields
generically, so no changes are needed there.
