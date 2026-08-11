# Fleet

A static page listing registered servers: name, region, uptime, memory. No build step and no dependencies.

## Running

Open `index.html` in a browser.

## Sorting

Click a column header to sort by it. Clicking the same header again reverses the order. Uptime and memory sort by their numeric values, so memory orders 4 GB before 32 GB rather than by the displayed text. Headers are buttons, so Tab and Enter work too.

## Files

| File | Contents |
| --- | --- |
| `index.html` | Markup. Column keys live in `data-key` on each `<th>`. |
| `style.css` | Styles, including the sort arrow driven by `aria-sort`. |
| `logic.js` | `SERVERS` data plus `formatMemory` and `sortRows`. No DOM, so it also loads under node. |
| `app.js` | Renders rows and handles header clicks. |

## Editing the data

Edit the `SERVERS` array in `logic.js` and reload. A new column needs a `<th data-key="...">` in `index.html` and a cell in `renderRows` in `app.js`.

## Check

`sortRows` runs under plain node:

```
node -e '
const { SERVERS, sortRows } = require("./logic.js");
console.log(sortRows(SERVERS, "memoryMB", "asc").map(s => s.name).join(","));
'
```

Prints `eos,boreas,dione,ares,cronus`.
