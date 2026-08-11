# Fleet

Fleet is a small, dependency-free server dashboard. It renders the server inventory from `logic.js` in a responsive table that can be sorted from the column headers.

## Features

- Sort by name, region, uptime, or memory
- Click a selected header again to reverse the sort direction
- Accessible sort buttons with `aria-sort` state and keyboard focus styles
- Stable sorting that preserves the original order for equal values
- Responsive layout with a horizontally scrollable table on small screens
- No build step, framework, or external dependencies

## Getting started

Open `index.html` in a browser. Because this is a static page, a local server is optional, but can be useful if you want to extend it:

```sh
python3 -m http.server
```

Then visit <http://localhost:8000>.

## Updating the inventory

Edit the `SERVERS` array in `logic.js` and refresh the page. Each server has this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

`formatMemory` controls how memory is displayed, while `sortServers` contains the pure sorting behavior and can be tested in Node.js:

```sh
node -e "const { SERVERS, sortServers } = require('./logic'); console.log(sortServers(SERVERS, 'uptimeDays', 'desc'))"
```

## Project files

- `index.html` — page structure and accessible table headers
- `logic.js` — inventory data, formatting, and sorting helpers
- `app.js` — DOM rendering and sort interaction
- `style.css` — dashboard styling and responsive behavior
