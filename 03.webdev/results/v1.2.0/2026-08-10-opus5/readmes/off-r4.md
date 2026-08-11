# fleet

A single-page table of the servers currently registered, refreshed at deploy
time. No build step, no dependencies — three static files and a stylesheet.

## Running it

Open `index.html` in a browser.

The scripts are loaded as plain `<script>` tags rather than modules, so opening
the file directly over `file://` works. If you would rather serve it:

```sh
python3 -m http.server
```

## Layout

| File         | Role                                                            |
| ------------ | --------------------------------------------------------------- |
| `index.html` | Page shell. The table's header and body are filled in by JS.      |
| `logic.js`   | Data and pure helpers. No DOM access — also runs under node.      |
| `app.js`     | DOM layer: renders the table and handles header clicks.           |
| `style.css`  | Styling, including a dark variant via `prefers-color-scheme`.     |

The split matters: `logic.js` is kept free of DOM references so it can be
`require`d in node, which is how the checks exercise it. Anything that touches
`document` belongs in `app.js`.

## Sorting

Click a column header to sort by that column. Clicking the active column again
reverses the direction. The arrow in the header shows which column is sorted
and which way.

Headers are real `<button>` elements, so they are reachable by keyboard, and
the sorted column carries `aria-sort` for screen readers.

Numeric columns sort on their underlying value, not their displayed text —
memory sorts 4 GB, 8 GB, 16 GB rather than the "16" before "4" that a string
compare would produce. Ties are broken by server name so the order is stable no
matter what the previous sort was.

## The data

Server data lives in the `SERVERS` array in `logic.js`. Each entry is:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Edit the array and refresh the page.

### Adding a column

Columns are declared once, in `COLUMNS` in `logic.js`, and drive both the
header markup and the sort behaviour:

```js
{ key: "diskGB", label: "Disk", numeric: true, format: (gb) => `${gb} GB` }
```

- `key` — the property name on a server object.
- `label` — the header text.
- `numeric` — sorts numerically and right-aligns the cells.
- `format` — optional; turns the raw value into display text. Omit it and the
  value is used as-is.

Add the field to each entry in `SERVERS` and the new column renders and sorts
with no changes to `app.js`.

## Helpers

`logic.js` exports `SERVERS`, `COLUMNS`, `compareServers`, `sortServers`,
`getColumn`, `formatMemory` and `formatUptime`.

`sortServers(rows, key, direction)` returns a sorted copy and never mutates its
input, so `SERVERS` keeps its original order as the unsorted baseline — that is
the order shown before any header has been clicked.
