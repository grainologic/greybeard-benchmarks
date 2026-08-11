# fleet

A tiny, dependency-free dashboard that lists servers in a table. No build
step, no framework — just static files you can open directly in a browser.

## Getting started

Open `index.html` in a browser. That's it.

## Features

- Renders server data as an HTML table
- Click a column header to sort by that column; click again to reverse
  the direction (ascending → descending)
- Sorted column is marked with an arrow and via `aria-sort` for
  accessibility
- Headers are keyboard-accessible (`Tab` + `Enter`/`Space`)

## Project layout

- `index.html` — page markup, table headers carry a `data-key` attribute
  used to identify which field to sort by
- `style.css` — styling, including sort indicators and hover states
- `logic.js` — data (`SERVERS`) and pure helper functions (`formatMemory`,
  `sortRows`, `compareValues`). Has no DOM dependency, so it also runs
  under plain Node — this is what any checks/tests exercise.
- `app.js` — DOM layer: renders rows into the table and wires up the
  click-to-sort behavior on the headers. Loaded after `logic.js`.

## Editing the data

Server data lives in `logic.js` — edit the `SERVERS` array and refresh
the page.

```js
const SERVERS = [
  { name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 },
  // ...
];
```

## Adding a sortable column

1. Add a `<th data-key="yourField" scope="col">` to `index.html`.
2. Add the corresponding cell to the loop in `renderRows` in `app.js`.

Sorting itself needs no extra code — `sortRows` in `logic.js` works on any
field name via `data-key`.
