# fleet

A small, static table of the servers currently registered. No framework, no
build step, no dependencies — three files and a browser.

## Running it

Open `index.html` in a browser.

Everything is loaded with plain `<script>` tags, so there is nothing to
install and nothing to compile. If you prefer to serve it over HTTP (for
example to avoid `file://` quirks), any static server works:

```sh
python3 -m http.server
# then visit http://localhost:8000
```

## Layout

| File | Role |
| --- | --- |
| `index.html` | Page structure and the table header |
| `logic.js` | Server data and pure helpers — no DOM access |
| `app.js` | Rendering and event wiring — all DOM access lives here |
| `style.css` | Styling, including a dark mode that follows the OS setting |

`logic.js` deliberately avoids touching the DOM so it can also be loaded
under plain node, which is how the checks exercise it:

```sh
node -e 'const { sortServers, SERVERS } = require("./logic.js");
         console.log(sortServers(SERVERS, "memoryMB", "desc"));'
```

## Sorting

Click any column header to sort by that column. Clicking the same header
again reverses the direction; clicking a different one starts again at
ascending. The active column is marked with an arrow (▲ / ▼) and with
`aria-sort`, and a short summary below the table reports the current
ordering for screen readers.

Each header is a real `<button>`, so sorting is reachable by keyboard —
tab to a header and press enter or space.

Two details worth knowing:

- **Columns sort on their underlying value, not on the rendered text.**
  Memory is displayed as `4 GB` / `64 GB` but sorts on the raw `memoryMB`
  number, so it orders 4, 8, 16, 32, 64 rather than alphabetically.
- **Ties break on name**, so repeated sorts of the same column always
  produce the same order. Rows with a missing value sort last in both
  directions instead of clumping at the top.

## Editing the data

Server records live in the `SERVERS` array in `logic.js`:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Add or edit an entry and refresh the page. The list is a static snapshot —
it is refreshed at deploy time, not fetched at runtime.

## Adding a column

1. Add the field to each record in `SERVERS`.
2. Add an entry to `COLUMNS` in `logic.js` with a `label` and a `type` of
   `"text"` or `"number"`. This is what makes the column sortable.
3. Add a `<th>` in `index.html` copying an existing one, setting `data-key`
   to the new field name. Use `class="numeric"` for numbers so the column
   is right-aligned.
4. Push the matching cell into the `cells` array in `renderRows`.
