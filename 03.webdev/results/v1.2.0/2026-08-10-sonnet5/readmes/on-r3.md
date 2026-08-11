# fleet

A static table of registered servers. No build step, no framework.

## Files

- `index.html`: page shell and table markup
- `logic.js`: the `SERVERS` data array plus pure helpers (`formatMemory`, `sortRows`). No DOM, so it also runs under plain node.
- `app.js`: renders rows and wires up click-to-sort on the column headers
- `style.css`: table styling

## Running it

Open `index.html` in a browser.

## Sorting

Click a column header to sort by it; click again to reverse the direction.
The active column shows an arrow indicating sort direction.

## Editing the data

Server data lives in the `SERVERS` array in `logic.js`.

## Checks

```
node -e "
const { SERVERS, sortRows } = require('./logic.js');
console.log(sortRows(SERVERS, 'uptimeDays', 1).map(s => s.uptimeDays));
"
```

`logic.js` has no DOM dependency, so its exports can be exercised directly
under node.
