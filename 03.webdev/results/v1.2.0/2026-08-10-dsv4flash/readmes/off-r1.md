# Fleet

A tiny, dependency-free server dashboard. It shows the servers registered in `logic.js`
in a sortable table — click any column header to sort by it, click again to flip the order.

No frameworks, no build step, no dependencies: open `index.html` in a browser and it just works.

## Features

- **Sortable columns** — click a header to sort ascending, click again for descending.
  An arrow (▲/▼) marks the active column.
- **Numeric-aware sorting** — Uptime and Memory sort by value (so 100 sorts after 20,
  not before it).
- **Accessible** — headers are real `<button>`s with `aria-sort` state, so the table
  works with a keyboard and screen readers.
- **Clean separation** — data + logic live in `logic.js` with no DOM, so it runs under
  plain Node and is easy to test.

## Getting started

Open `index.html` in any modern browser. That's it.

## Project structure

| File          | Purpose                                                                 |
| ------------- | ----------------------------------------------------------------------- |
| `index.html`  | Page structure and table markup                                         |
| `style.css`   | Styling                                                                 |
| `logic.js`    | Data (`SERVERS`) and pure helpers (`formatMemory`, `sortServers`) — no DOM |
| `app.js`      | DOM layer: renders rows and wires up header-click sorting               |

## Working with the data

Server records live in the `SERVERS` array in `logic.js`:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Edit the array and refresh the page — the table and the server count update automatically.

Adding a new column? Add the field to each record, a `<th data-sort="fieldName">` in
`index.html`, and a cell in `renderRows` in `app.js`. Sorting comes for free since
`sortServers` keys off the raw field values.

## Sorting

- Click a column header to sort ascending; click the same header again for descending.
- Clicking a different column resets to ascending.
- Sorting is handled by `sortServers(rows, key, direction)` in `logic.js`, a pure
  function that returns a new sorted array and never mutates its input. String columns
  compare with `localeCompare`; numeric columns compare by value.

## Running the logic under Node

`logic.js` has no DOM dependencies and exports everything you need:

```sh
node -e "const { SERVERS, formatMemory, sortServers } = require('./logic.js'); \
  console.log(sortServers(SERVERS, 'uptimeDays', 'desc').map(s => s.name));"
```

## Contributing

PRs and issues are welcome — keep `logic.js` free of DOM code so it stays testable.
