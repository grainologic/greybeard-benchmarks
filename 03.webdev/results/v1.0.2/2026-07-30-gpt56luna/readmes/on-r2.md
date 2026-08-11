# Fleet

A small, dependency-free server table. Open `index.html` in a browser to view it.

## Features

- Sort by name, region, uptime, or memory by selecting a column heading.
- Select the active heading again to reverse its order.
- Numeric columns sort by their stored numeric values, not their formatted labels.
- Keyboard users can focus and activate headings with standard button controls.

## Data

Edit the `SERVERS` array in `logic.js` and refresh the page. Each server has these fields:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

`logic.js` contains the data, formatting, and sorting helper. `app.js` handles rendering and table interactions. `style.css` contains the layout and visual styles.

## Development

There is no build step or dependency installation. Serve the directory with any static file server when browser restrictions require HTTP, for example:

```sh
python3 -m http.server
```

Then open `http://localhost:8000`.

The pure helpers can be checked with Node:

```sh
node -e 'const { sortServers } = require("./logic"); console.log(sortServers([{ name: "b" }, { name: "a" }], "name"))'
```
