# fleet

A static table of registered servers. No build step, no framework.

## Running it

Open `index.html` in a browser.

## Sorting

Click a column header to sort by that column. Click it again to reverse
direction. The active column and direction show as an arrow in the header.

## Files

- `logic.js`: server data (`SERVERS`) and pure helpers (`formatMemory`,
  `sortRows`). No DOM code, so it also runs under plain `node` for checks.
- `app.js`: renders rows into the table and wires up header clicks.
- `index.html`: page structure. Column headers carry a `data-key`
  attribute naming the field they sort by.
- `style.css`: styling.

## Editing the data

Add or edit entries in the `SERVERS` array in `logic.js`, then refresh the
page.

## Checks

```
node -e "require('./logic.js')"
```

`logic.js` has no DOM dependency, so its exports (`SERVERS`, `formatMemory`,
`sortRows`) can be exercised directly under node.
