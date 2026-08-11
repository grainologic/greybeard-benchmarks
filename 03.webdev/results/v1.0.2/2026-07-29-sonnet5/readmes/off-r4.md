# Fleet

A small, dependency-free dashboard that lists registered servers in a
sortable table. No build step, no framework — just static HTML/CSS/JS.

## Getting started

Open `index.html` in a browser. That's it.

## Features

- Renders server data (name, region, uptime, memory) into a table
- Click a column header to sort by that column; click again to reverse
  the direction. The active column and sort direction are shown with an
  arrow indicator
- Sortable headers are keyboard-accessible (`Tab` to focus, `Enter`/`Space`
  to sort)

## Project layout

- `index.html` — page markup and table structure
- `style.css` — table and layout styling
- `logic.js` — data (`SERVERS`) and pure helper functions (`formatMemory`,
  `sortServers`). Has no DOM dependency, so it also loads under plain Node,
  which is how it can be unit tested
- `app.js` — DOM layer: renders rows into the table and wires up the
  click-to-sort header behavior

## Updating server data

Edit the `SERVERS` array in `logic.js` and refresh the page:

```js
const SERVERS = [
  { name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 },
  // ...
];
```

Each entry needs `name`, `region`, `uptimeDays`, and `memoryMB`. Memory is
formatted for display (`formatMemory`) as GB when >= 1024 MB, otherwise MB.

## Sorting behavior

`sortServers(rows, key, direction)` in `logic.js` returns a new, sorted
array without mutating the input:

- `key` is one of `name`, `region`, `uptimeDays`, `memoryMB`
- `direction` is `"asc"` (default) or `"desc"`
- String columns sort case-insensitively; numeric columns sort numerically

`app.js` calls this when a header is clicked and re-renders the table body.

## Contributing

Keep `logic.js` free of DOM code so it stays easy to test under Node.
