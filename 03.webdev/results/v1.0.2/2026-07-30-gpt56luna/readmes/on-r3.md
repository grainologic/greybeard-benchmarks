# Fleet

A small, dependency-free server dashboard. Open `index.html` in a browser to view the registered servers.

## Features

- Sort by name, region, uptime, or memory by selecting a column header.
- Select the same header again to reverse its sort direction.
- Numeric columns sort by their underlying values, not their display text.
- Responsive layout with keyboard-accessible sort controls.

## Data

Edit the `SERVERS` array in `logic.js`, then refresh the page. Each server has these fields:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

## Files

- `index.html` contains the page structure and table headers.
- `logic.js` contains the server data and memory formatter.
- `app.js` renders rows and handles sorting.
- `style.css` contains the dashboard styles.

## Development

There are no dependencies or build steps. Open `index.html` directly, or serve the directory with any static file server.
