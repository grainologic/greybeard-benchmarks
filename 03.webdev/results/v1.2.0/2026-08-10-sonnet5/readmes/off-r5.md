# fleet

A tiny, dependency-free dashboard that lists the servers in your fleet. No
build step, no framework — just static HTML/CSS/JS.

## Features

- Renders server data (name, region, uptime, memory) into a table
- Click any column header to sort by it; click again to reverse the
  direction. The active column shows an arrow indicating sort direction
- Sorting is non-destructive — the underlying data is never mutated

## Getting started

Open `index.html` directly in a browser, or serve the folder with any
static file server, e.g.:

```sh
npx serve .
```

## Project layout

- `index.html` — page markup and table shell
- `style.css` — styling, including sort indicators and hover states
- `logic.js` — data (`SERVERS`) and pure helpers (`formatMemory`,
  `sortRows`). Has no DOM dependency, so it also runs under plain Node —
  useful for testing the sorting/formatting logic in isolation
- `app.js` — DOM layer: renders rows and wires up click-to-sort headers

## Updating the data

Server data lives in `logic.js`. Edit the `SERVERS` array and refresh the
page — each entry looks like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

## Adding a column

1. Add a `<th data-key="yourField">` to the header row in `index.html`.
2. Include the corresponding value when building cells in `renderRows`
   (`app.js`).

The `data-key` attribute is what the sort logic uses to know which field
to sort by, so it must match a property name on the objects in `SERVERS`.
