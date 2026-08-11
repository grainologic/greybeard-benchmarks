# fleet

Lists registered servers in a sortable table. Purely client-side: open
the HTML file in a browser and it works.

## Data

Edit the `SERVERS` array in `logic.js` and refresh the page. Each entry
is an object with `name`, `region`, `uptimeDays`, and `memoryMB`.

## Files

| Path        | What it is                              |
|-------------|-----------------------------------------|
| `logic.js`  | Data and pure helpers (no DOM, testable under node) |
| `app.js`    | DOM rendering and sort logic            |
| `index.html`| Page structure                          |
| `style.css` | Visual presentation                     |
