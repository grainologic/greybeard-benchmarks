# fleet

A tiny, dependency-free server fleet dashboard. It lists the servers currently
registered — name, region, uptime, and memory — and lets you sort by any column,
just by clicking the header.

## Features

- **Sortable columns** — click a column header to sort ascending, click again
  for descending, and a third time to return to the original order. Numeric
  columns (uptime, memory) sort numerically; text columns sort
  case-insensitively.
- **Accessible** — the sort controls are real `<button>`s (keyboard focusable),
  headers expose `aria-sort`, and the row count is announced to screen readers.
- **Zero dependencies** — no build step, no framework. Open `index.html` and it
  runs.

## Getting started

Open `index.html` in any modern browser. That's it.

## Project layout

| File         | Purpose                                                                       |
| ------------ | ----------------------------------------------------------------------------- |
| `index.html` | Page structure and the table markup, including the sortable column headers.   |
| `logic.js`   | The data (`SERVERS`) and pure helpers (`formatMemory`, `sortServers`). No DOM — it also runs under plain Node. |
| `app.js`     | DOM layer: renders rows into the table and wires up the sorting behaviour.    |
| `style.css`  | Styling.                                                                      |

## Working with the data

Server records live in the `SERVERS` array in `logic.js`:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Edit the array and refresh the page. `sortServers` is a pure function, so it can
be exercised from Node as well:

```sh
node -e "const { SERVERS, sortServers } = require('./logic.js'); \
console.log(sortServers(SERVERS, 'memoryMB', 'desc').map(s => s.name))"
```

## License

MIT
