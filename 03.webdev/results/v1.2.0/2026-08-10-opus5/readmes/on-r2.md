# Fleet

A static page listing registered servers: name, region, uptime in days, and memory.

## Running it

Open `index.html` in a browser. No build step, no dependencies.

## Sorting

Click a column header to sort by it; click the same header again to reverse.
An arrow in the header shows the current column and direction. Headers are
buttons, so the keyboard reaches them and `aria-sort` announces the state.

Name and region sort as text. Uptime and memory sort by their numeric values,
so "32 GB" orders above "8 GB".

## The data

`SERVERS` in `logic.js` holds the rows. Edit the array and reload the page.

## Files

| File | Contents |
| --- | --- |
| `logic.js` | `SERVERS`, `formatMemory`, `sortRows`. No DOM, so it also runs under node. |
| `app.js` | Renders rows and handles header clicks. |
| `index.html` | Page and table markup. |
| `style.css` | Styles. |

## Checking a change to logic.js

```
node -e 'const {SERVERS,sortRows}=require("./logic.js");
console.log(sortRows(SERVERS,"memoryMB","ascending").map(s=>s.memoryMB).join(","))'
```

Prints `4096,8192,16384,32768,65536`.
