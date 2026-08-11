# Fleet

A single-page table of the servers currently registered. No framework, no build
step, no dependencies — three static files opened straight from disk.

## Running it

Open `index.html` in a browser.

Some browsers restrict `file://` pages; if the table comes up empty, serve the
directory instead:

```sh
python3 -m http.server
# then visit http://localhost:8000
```

## Using the table

Click any column header to sort by it. Clicking the same header again reverses
the direction; the arrow in the header shows which column is active and which
way it is pointing.

Sorting works on the underlying values rather than the rendered text, so
`Memory` orders by megabytes (4 GB before 64 GB) instead of alphabetically, and
`Uptime` orders numerically. Rows that tie fall back to name order, so repeated
sorts are stable. Headers are real buttons: they are reachable by Tab and
activate with Enter or Space, and expose `aria-sort` to screen readers.

## Layout

| File | Contents |
| --- | --- |
| `index.html` | Page shell and the empty table that gets filled in at load |
| `logic.js` | The `SERVERS` data, column definitions, formatters, sorting |
| `app.js` | Everything that touches the DOM: rendering and click handling |
| `style.css` | Styling, including a dark theme via `prefers-color-scheme` |

`logic.js` deliberately contains no DOM code. It is loaded by the page as a
plain script and also exports through `module.exports`, so it can be required
directly under node — which is how the checks exercise it:

```js
const { SERVERS, sortServers } = require("./logic.js");
sortServers(SERVERS, "memoryMB", "desc");
```

`sortServers` returns a new array and never reorders its input.

## Changing the data

Edit the `SERVERS` array in `logic.js` and reload. Each entry is:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Memory is stored in megabytes and formatted for display by `formatMemory`.

## Adding a column

Add the field to every entry in `SERVERS`, then add an entry to the `COLUMNS`
array in `logic.js`:

```js
{ key: "region", label: "Region", numeric: false, format: (s) => s.region }
```

`COLUMNS` drives both the header and the body, so a column's sort key cannot
drift away from the cell it labels — nothing in `app.js` needs to change. Set
`numeric: true` to right-align the column and sort it as a number.
