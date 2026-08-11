# Fleet

Fleet is a small, dependency-free server inventory dashboard. It renders a responsive table from local data and runs directly in the browser—no build step or framework required.

## Features

- Sort any column by selecting its heading
- Toggle between ascending and descending order
- Correct numeric sorting for uptime and memory (using the raw values, not the formatted labels)
- Stable, case-insensitive text sorting
- Accessible sort state, keyboard-operable controls, and live status updates
- Responsive table layout with clear row and focus states

## Run locally

You can open `index.html` directly in a modern browser. To serve it over HTTP instead, run a static file server from this directory, for example:

```sh
python -m http.server 8000
```

Then visit <http://localhost:8000>.

There are no dependencies to install and no compilation step.

## Server data

Inventory data is the `SERVERS` array in [`logic.js`](logic.js):

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

Add or edit entries there, then reload the page. `uptimeDays` and `memoryMB` should be numbers so those columns sort numerically. Memory is stored in megabytes and displayed in gigabytes when it is at least 1024 MB.

## Project structure

- [`index.html`](index.html) — page and accessible table markup
- [`style.css`](style.css) — responsive layout and visual styling
- [`logic.js`](logic.js) — server data, formatting, and pure sorting logic
- [`app.js`](app.js) — rendering and sort interactions

`sortServers` returns a new array and does not mutate `SERVERS`. In Node-based checks, the data and pure helpers can be imported with:

```js
const { SERVERS, formatMemory, sortServers } = require("./logic.js");
```
