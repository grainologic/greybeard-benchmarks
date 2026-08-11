# Fleet

A small, dependency-free server table that runs directly in a browser.

## Features

- Sort by name, region, uptime, or memory by selecting a column header.
- Select the same header again to reverse its sort direction.
- Numeric columns sort by their underlying values, not their formatted labels.
- Sort controls expose the current direction to screen readers.
- The table remains usable on narrow screens with horizontal scrolling.

## Run it

Open `index.html` in a browser. No build step or server is required.

## Change the data

Edit the `SERVERS` array in `logic.js`, then reload the page. Each server has this shape:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

`formatMemory` converts the memory value to the label shown in the table. The raw `uptimeDays` and `memoryMB` values remain available to sorting.

## Files

- `index.html` contains the page and table headings.
- `logic.js` contains the server data and formatting helper.
- `app.js` renders rows and handles sorting.
- `style.css` contains the layout and table styles.
