# fleet

A static table of servers. Open `index.html` in a browser.

## Files

- `index.html`: page markup and table headers
- `logic.js`: server data and pure helpers (`formatMemory`, `sortRows`). No DOM, so it also runs under plain `node`.
- `app.js`: renders rows into the table and wires up column sorting
- `style.css`: styling

## Data

Server data is the `SERVERS` array in `logic.js`. Edit it and reload the page.

## Sorting

Click a column header to sort by that column; click again to reverse the
direction. The active column and direction show as an arrow in the header.

## Checks

`logic.js` has no DOM dependency, so its helpers can be exercised directly:

```
node -e 'const {SERVERS, sortRows} = require("./logic.js"); console.log(sortRows(SERVERS, "name", 1).map(s => s.name))'
```
