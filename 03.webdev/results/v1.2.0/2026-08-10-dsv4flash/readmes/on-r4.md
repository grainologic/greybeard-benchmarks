# fleet

Static page listing registered servers. No build step, no dependencies: open `index.html` in a browser.

## Files

- `logic.js`: the `SERVERS` data plus pure helpers `formatMemory` and `sortServers`. No DOM, so it runs under plain node for checks.
- `app.js`: renders rows and wires the column headers.
- `index.html`, `style.css`: page and styling.

## Sorting

Click a column header to sort by it; click again to flip ascending and descending. The active header shows an arrow and `aria-sort`. Memory sorts by the raw `memoryMB` value, not the formatted label.

## Changing the data

Edit the `SERVERS` array in `logic.js` and refresh. Sort keys are `name`, `region`, `uptimeDays`, `memoryMB`.

## Checks

    node -e "const {SERVERS, sortServers} = require('./logic.js'); console.log(sortServers(SERVERS, 'memoryMB', 'desc').map(s => s.name).join(', '))"
