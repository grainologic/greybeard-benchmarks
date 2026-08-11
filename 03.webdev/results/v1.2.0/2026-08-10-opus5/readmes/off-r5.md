# fleet

A single-page table of the servers we have registered. No build step, no
dependencies — three static files you can open straight from disk.

## Running it

Open `index.html` in a browser.

Some browsers restrict `file://` pages; if anything looks off, serve the
directory instead:

```
python3 -m http.server
```

...then visit http://localhost:8000.

## Files

| File         | What's in it                                                |
| ------------ | ----------------------------------------------------------- |
| `index.html` | Page structure and the table's column headers                |
| `logic.js`   | The `SERVERS` data plus pure helpers (no DOM — see below)    |
| `app.js`     | Rendering and sorting interaction                            |
| `style.css`  | Styling, including a dark-mode variant                       |

## The data

Server data lives in the `SERVERS` array in `logic.js`. Each entry looks like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Edit the array and refresh the page.

Memory is stored in megabytes and displayed via `formatMemory()`, which rounds
to gigabytes once a value reaches 1024 MB. Sorting always uses the raw number,
so "4 GB" and "512 MB" order correctly against each other.

### Adding a column

1. Add the field to each object in `SERVERS`.
2. Add a `<th>` to `index.html` with a matching `data-key`. Add
   `class="numeric"` if it holds numbers, which right-aligns it.
3. Add the key to `COLUMN_KEYS` in `app.js`, in column order.

Sorting picks the field up automatically from the header's `data-key`.

## Sorting

Click any column header to sort by it; click the same header again to reverse
the direction. Text columns start A→Z and numeric columns start with the
largest value, which is usually what you want from "uptime" or "memory". The
active column is highlighted and shows an arrow, and the line below the table
says what the current sort is.

Headers are real `<button>` elements, so they are reachable by keyboard and
carry `aria-sort` for screen readers. They are upgraded by `app.js` at load
time — with JavaScript off, the table still renders as plain HTML.

Ties keep their previous order (the sort is stable), so sorting by name and
then by region gives you regions grouped with names ordered within each.

## Notes for changes

`logic.js` deliberately contains no DOM code: it is loaded under plain Node by
the checks, so keep it importable.

```js
const { SERVERS, sortServers, formatMemory } = require("./logic.js");
sortServers(SERVERS, "uptimeDays", "desc"); // returns a new array
```

`sortServers` never mutates its input, and returns the rows unchanged if the
key is missing from the data.
