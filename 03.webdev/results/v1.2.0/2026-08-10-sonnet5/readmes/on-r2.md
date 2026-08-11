# fleet

Static server table. No build step, no framework.

## Running it

Open `index.html` in a browser.

## Editing data

Server data is the `SERVERS` array in `logic.js`. Add or edit an entry and
refresh the page.

## Sorting

Click a column header to sort by that column; click again to reverse the
direction. The active column shows an arrow.

## Files

- `logic.js` - data and pure helpers (`formatMemory`). No DOM code, so it also
  runs under plain `node` for checks.
- `app.js` - renders rows and wires up header click-to-sort.
- `index.html`, `style.css` - markup and styling.
