# fleet

A small, dependency-free dashboard for viewing your server fleet. It's a
static HTML page backed by a plain JS data file — no build step, no
framework.

## Features

- Renders a table of servers from a plain JS array
- Click any column header to sort by that column; click again to reverse
  the direction
- Sort state is shown in the header (▲/▼) via `aria-sort`, so it also reads
  sensibly to assistive tech
- Zero dependencies, zero configuration

## Getting started

Just open `index.html` in a browser. That's it — no server or build step
required.

## Updating the data

Server data lives in `logic.js`, in the `SERVERS` array. Each entry looks
like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Add, remove, or edit entries and refresh the page.

## How it's structured

- `logic.js` — data (`SERVERS`) and pure helpers (`formatMemory`,
  `sortRows`, `compareValues`). Has no DOM dependency, so it also runs
  directly under Node, which is how it gets tested.
- `app.js` — DOM layer. Renders rows into the table and wires up the
  sortable column headers.
- `index.html` / `style.css` — markup and styling.

## Contributing

PRs welcome. Since `logic.js` is plain, framework-free JS, you can sanity
check changes to it directly with Node, e.g.:

```sh
node -e "const {SERVERS, sortRows} = require('./logic.js'); console.log(sortRows(SERVERS, 'name'));"
```
