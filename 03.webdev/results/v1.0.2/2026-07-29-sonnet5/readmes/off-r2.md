# fleet

A tiny, dependency-free dashboard that lists the servers in your fleet as a
sortable HTML table.

## Getting started

Open `index.html` in a browser. There's no build step and no server required.

## Sorting

Click any column header to sort the table by that column. Click it again to
reverse the direction. The active column is highlighted and shows an arrow
indicating the current sort direction.

## Project layout

- `logic.js` — data and pure helper functions (`SERVERS`, `formatMemory`,
  `COLUMNS`, `sortRows`). This file has no DOM dependency, so it also runs
  directly under Node, which is what any automated checks exercise.
- `app.js` — the DOM layer. Renders the table header/rows and wires up the
  click-to-sort behavior on top of the helpers in `logic.js`.
- `index.html` — page shell; the table body and header cells are rendered by
  `app.js` at load time.
- `style.css` — styling, including the sort-direction indicators on column
  headers.

## Updating the data

Server data lives in `logic.js` — edit the `SERVERS` array and refresh the
page. Each entry looks like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

If you add a new column, add a matching entry to the `COLUMNS` array (with a
`key`, display `label`, and comparison `type` of `"string"` or `"number"`) and
extend the cell list in `renderRows` in `app.js`.
