# Fleet

A small, dependency-free server dashboard. Fleet renders the server inventory from `logic.js` in a responsive table with accessible, client-side sorting.

## Features

- Sort by **Name**, **Region**, **Uptime**, or **Memory** by selecting a column heading.
- Select the same heading again to reverse the order.
- Numeric fields sort numerically (rather than alphabetically), and equal values retain their original order.
- The active direction is shown with an arrow, `aria-sort`, and a live status message.
- Responsive layout with a horizontally scrollable table on narrow screens.
- No build step, framework, or external dependencies.

## Getting started

Open `index.html` directly in a modern browser. The app is entirely static, so it can also be served by any basic static file server, for example:

```sh
python3 -m http.server
```

Then visit <http://localhost:8000>.

## Updating the inventory

Edit the `SERVERS` array in `logic.js`. Each server has this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

Reload the page after changing the data. `logic.js` contains the data and pure helpers; `app.js` owns rendering and sorting behavior.

## Files

- `index.html` — page structure and table headings
- `style.css` — responsive dashboard styling
- `logic.js` — server data, formatting, and stable sorting helper
- `app.js` — DOM rendering and sort interaction

## Development

There are no install or build commands. To make a change, edit the files and refresh the browser. The pure helpers can also be loaded in Node.js:

```sh
node -e 'const { SERVERS, sortServers } = require("./logic.js"); console.log(sortServers(SERVERS, "uptimeDays"));'
```
