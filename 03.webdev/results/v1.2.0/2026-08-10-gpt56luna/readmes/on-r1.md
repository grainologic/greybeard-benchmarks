# Fleet

A small browser dashboard for the registered servers in `logic.js`.

## Features

- Sort by name, region, uptime, or memory by clicking a column header.
- Click the active header again to reverse the sort.
- Keyboard-accessible sort buttons with ascending and descending indicators.
- No build step or dependencies.

## Run it

Open `index.html` in a browser. The table is populated when the page loads.

## Change the data

Edit the `SERVERS` array in `logic.js`, then reload the page. Each server has these fields:

```js
{ name, region, uptimeDays, memoryMB }
```

`memoryMB` is displayed in GB when it is at least 1024 MB.

## Files

- `index.html` contains the table structure and sortable headers.
- `logic.js` contains the data and memory formatter.
- `app.js` renders rows and handles sorting.
- `style.css` contains the layout and table styles.
