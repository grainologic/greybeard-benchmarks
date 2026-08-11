# Fleet

A static, single-page table of registered servers. No build step, no framework.

## Running it

Open `index.html` in a browser. That's the whole setup.

## Files

- `index.html`: page structure and table headers
- `logic.js`: the `SERVERS` data array and pure helpers (`formatMemory`, `sortRows`). Has no DOM code, so it also runs under plain `node` for quick checks.
- `app.js`: DOM layer, renders rows and wires up click-to-sort on the column headers
- `style.css`: styling

## Sorting

Click a column header to sort by that column, ascending. Click again to reverse to descending. The active column shows an arrow indicating direction.

## Editing the data

Server entries live in the `SERVERS` array in `logic.js`:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Add, remove, or edit entries and refresh the page.
