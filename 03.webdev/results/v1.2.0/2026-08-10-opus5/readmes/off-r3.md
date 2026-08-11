# fleet

A single-page table of the servers currently registered, refreshed at deploy time.
No build step, no dependencies — three static files and a browser.

## Running it

Open `index.html` in a browser.

Some browsers restrict `file://` pages, so if anything looks off, serve the
directory instead:

```sh
python3 -m http.server
# then visit http://localhost:8000
```

## Sorting

Click any column header to sort by that column. Clicking the same header again
reverses the direction; clicking a different one starts over at ascending. The
active column shows an arrow (▲ ascending, ▼ descending).

A few details worth knowing:

- **Memory sorts by its underlying megabyte value**, not by the displayed text,
  so `64 GB` correctly ranks above `8 GB`.
- Text columns compare case-insensitively.
- Sorting is stable: rows that tie keep the order they were already in, so you
  can sort by name and then by region to get grouped-and-alphabetised output.
- Headers are real buttons, so they work with the keyboard (Tab, then Enter or
  Space) and report the current sort to screen readers via `aria-sort`.

Sort state lives in memory only — reloading the page returns to the order the
rows are declared in.

## Editing the data

Server data lives in the `SERVERS` array in `logic.js`. Edit it and refresh.

To add or remove a **column**, update `COLUMNS` in the same file:

```js
{ key: "region", label: "Region", type: "text" }
```

- `key` — the property to read off each server object
- `label` — the header text
- `type` — `"text"` or `"number"`; controls how the column is compared when
  sorted and whether cells are right-aligned
- `format` — optional function to turn the raw value into display text
  (`memoryMB` uses `formatMemory` to render `32768` as `32 GB`)

`COLUMNS` drives both the header row and the body, so that one entry is all
that's needed — the `<table>` in `index.html` is intentionally empty.

## Layout

| File | Contains |
| --- | --- |
| `index.html` | Page shell and the empty table that gets filled in |
| `logic.js` | Data, column definitions, and pure helpers. **No DOM access** |
| `app.js` | Rendering and event handling. Loaded after `logic.js` |
| `style.css` | Styling, including a dark theme via `prefers-color-scheme` |

The split matters: `logic.js` is written to run under plain `node`, which is how
the checks exercise it. Keep DOM code out of it, and export anything new from
the `module.exports` block at the bottom.

```sh
node -e 'const {sortServers, SERVERS} = require("./logic.js");
         console.log(sortServers(SERVERS, "memoryMB", "desc"))'
```

`sortServers` returns a sorted copy and never mutates its input.
