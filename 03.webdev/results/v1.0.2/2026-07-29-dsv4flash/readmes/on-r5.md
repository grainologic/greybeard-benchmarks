# fleet

A read-only table of registered servers, refreshed at deploy time.

## Use

Open `index.html` in a browser. Click column headers to sort by that column; click again to reverse.

## Data

Edit the `SERVERS` array in `logic.js` and refresh the page. `logic.js` is also `require()`-able from Node for tests; it has no DOM dependencies.

## Files

| File | Purpose |
|------|---------|
| `index.html` | Page shell |
| `style.css` | Table styling |
| `logic.js` | Server data and pure helpers (`formatMemory`) |
| `app.js` | DOM rendering, sort logic |
