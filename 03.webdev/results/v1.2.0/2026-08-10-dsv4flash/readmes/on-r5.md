# fleet

Single-page server dashboard. Renders the `SERVERS` data in `logic.js` as a
sortable table. No build step, no dependencies: open `index.html` in a browser.

## Data

Edit the `SERVERS` array in `logic.js` and refresh the page. Each entry is one
server:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

`memoryMB` is in megabytes; values of 1024 or more display as GB.

## Sorting

Click a column header to sort that column ascending; click the same header
again to toggle descending. A new column starts ascending. Uptime and Memory
sort by their numeric values, not the formatted text. The active column shows
an arrow, and ties keep their original order.

## Files

- `logic.js` - data and pure helpers (sorting, memory formatting), no DOM, runs under plain node
- `app.js` - renders the table and wires header clicks
- `index.html` - page shell
- `style.css` - styling
