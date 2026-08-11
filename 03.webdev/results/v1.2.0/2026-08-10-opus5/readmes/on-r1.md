# fleet

A static page listing registered servers in a table. No build step, no dependencies.

Open `index.html` in a browser.

## Sorting

Click a column header to sort by it. Clicking the same header again reverses the
order. Uptime and Memory sort by their numeric values, so Memory orders by
megabytes rather than by the displayed "32 GB" text.

Headers are buttons, so sorting works from the keyboard, and the current column
carries `aria-sort` for screen readers.

## The data

`SERVERS` in `logic.js` holds the rows. Edit the array and reload the page.

## Files

| File | Contents |
| --- | --- |
| `logic.js` | `SERVERS`, `formatMemory`, `sortServers`. No DOM, so it also runs under node. |
| `app.js` | Renders rows and handles header clicks. |
| `index.html` | Page and table markup. |
| `style.css` | Styles. |

## Checking a change

`logic.js` exports under CommonJS, so the pure parts run directly:

```
node -e 'const {SERVERS, sortServers} = require("./logic.js");
console.log(sortServers(SERVERS, "memoryMB", "asc").map(s => s.name).join(","))'
```

prints:

```
eos,boreas,dione,ares,cronus
```
