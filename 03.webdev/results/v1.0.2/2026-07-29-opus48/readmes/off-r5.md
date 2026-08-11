# Fleet

A tiny, dependency-free dashboard that lists your registered servers in a
sortable table. No build step, no framework — just open the page.

## Running it

Open `index.html` in a browser. That's the whole setup.

## Using the table

Click any column header to sort by that column. Click the same header again to
flip between ascending and descending. The active column shows an arrow (↑/↓)
indicating the current direction; sortable columns you haven't clicked show a
neutral ↕. Numeric columns (Uptime, Memory) sort by value, and text columns
sort alphabetically. Headers are keyboard-focusable, so you can tab to a column
and press Enter/Space to sort.

## Editing the data

Server data lives in the `SERVERS` array in `logic.js`. Each entry looks like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Edit the array and refresh the page.

## Project layout

- `index.html` — page markup and table structure.
- `logic.js` — data (`SERVERS`) and pure helpers: `formatMemory`,
  `sortServers`, and the `COLUMNS` metadata. This file has no DOM references,
  so it also runs under plain Node.
- `app.js` — the DOM layer: renders rows and wires up header-click sorting.
- `style.css` — styling.

### `sortServers(rows, key, dir)`

Returns a new, sorted array without mutating the input. `key` is a column key
(`name`, `region`, `uptimeDays`, `memoryMB`) and `dir` is `"asc"` (default) or
`"desc"`. Numeric columns are compared by value; text columns use a
locale-aware, case-insensitive comparison. Unknown keys return an unsorted
copy. Sorting is stable, so rows that tie keep their original order.
