# Fleet

A single-page table of registered servers. No build step, no dependencies.

## Running it

Open `index.html` in a browser.

## Sorting

Click a column header to sort by it; click the same header again to reverse.
The arrow in the header shows the current column and direction. Headers are
buttons, so they work by keyboard, and the direction is exposed to screen
readers through `aria-sort`.

Uptime and memory sort on their numeric values, not the displayed text, so
`4096 MB` sorts below `32 GB`. The table loads sorted by name.

## The data

`logic.js` holds the `SERVERS` array. Edit it and refresh.

## Layout

- `logic.js` data and pure helpers (`formatMemory`, `sortRows`), no DOM, so it
  loads under plain `node`
- `app.js` rendering and click handling
- `index.html` table markup
- `style.css` styles

## Checking a change to logic.js

```sh
node -e '
const { SERVERS, sortRows } = require("./logic.js");
console.log(sortRows(SERVERS, "memoryMB", "asc").map(s => s.name).join(","));
'
```

Prints `eos,boreas,dione,ares,cronus`.
