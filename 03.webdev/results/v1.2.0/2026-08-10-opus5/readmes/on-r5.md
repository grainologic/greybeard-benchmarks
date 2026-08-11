# Fleet

A static page listing registered servers: name, region, uptime in days, and memory.

## Running it

Open `index.html` in a browser. No build step, no dependencies.

## Sorting

Click a column header to sort by it; click the same header again to reverse.
An arrow in the header shows the current column and direction. Headers are
buttons, so Tab and Enter work too.

Memory sorts by megabytes, not by the displayed text, so "512 MB" comes
before "4 GB".

## The data

`logic.js` holds the `SERVERS` array and the pure helpers (`formatMemory`,
`sortRows`). It has no DOM references and loads under plain node:

```
node -e 'const {SERVERS, sortRows} = require("./logic.js"); console.log(sortRows(SERVERS, "memoryMB", "asc"))'
```

Edit the array and reload the page to change what is listed.

## Files

| File | Contents |
| --- | --- |
| `index.html` | Table markup and header buttons |
| `logic.js` | Data and pure helpers |
| `app.js` | Rendering and click-to-sort wiring |
| `style.css` | Styling |
