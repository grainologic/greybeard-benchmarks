# Fleet

A small, dependency-free server inventory dashboard. Fleet renders a static server list in a clean, responsive table and lets you sort every column without reloading the page.

## Features

- Sort by name, region, uptime, or memory
- Click a heading again to reverse the sort direction
- Correct numeric sorting for uptime and memory (rather than sorting formatted text)
- Accessible keyboard controls and `aria-sort` state
- Stable sorting that leaves the source data unchanged
- Responsive layout with horizontal scrolling on small screens
- No build step or runtime dependencies

## Run locally

Open `index.html` directly in a modern browser, or serve the directory with any static file server. For example:

```sh
python -m http.server 8000
```

Then visit <http://localhost:8000>.

## Using the table

Select any column heading to sort that column in ascending order. Select it a second time to sort descending. Column headings are buttons, so they can also be reached with <kbd>Tab</kbd> and activated with <kbd>Enter</kbd> or <kbd>Space</kbd>.

## Updating server data

Server records are stored in the `SERVERS` array in [`logic.js`](logic.js):

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Add or edit records using the same fields, then refresh the browser. Memory is stored in megabytes and displayed in gigabytes when it is at least 1024 MB.

## Project structure

- [`index.html`](index.html) — page structure and accessible table headings
- [`style.css`](style.css) — layout, table states, and responsive styling
- [`logic.js`](logic.js) — server data, memory formatting, and pure sorting logic
- [`app.js`](app.js) — rendering, interaction state, and DOM updates

The pure helpers in `logic.js` can also be loaded in Node:

```js
const { SERVERS, sortServers } = require("./logic.js");
const byUptime = sortServers(SERVERS, "uptimeDays", "descending");
```

## Development

There is no compilation step. Keep data and reusable helpers in `logic.js`, and browser-specific behavior in `app.js`. After making changes, verify all four columns in both sort directions and check keyboard navigation at desktop and mobile widths.
