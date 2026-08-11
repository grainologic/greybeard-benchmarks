# Fleet

Fleet is a small, dependency-free server inventory dashboard. It displays each server's name, region, uptime, and memory in a responsive table.

## Features

- Sort by any column in ascending or descending order
- Correct numeric sorting for uptime and memory (rather than sorting display text)
- Accessible keyboard controls, sort state, and screen-reader announcements
- Sticky table headings, alternating rows, hover states, and a scrollable responsive layout
- No framework, package install, or build step

## Run locally

Open `index.html` directly in a modern browser, or serve this directory with any static file server. For example:

```sh
python -m http.server 8000
```

Then visit <http://localhost:8000>.

Click a column heading to sort ascending; click it again to reverse the order. Column headings can also be reached with <kbd>Tab</kbd> and activated with <kbd>Enter</kbd> or <kbd>Space</kbd>.

## Project structure

| File | Purpose |
| --- | --- |
| `index.html` | Page markup and accessible table headings |
| `style.css` | Layout, responsive table, and interaction styles |
| `logic.js` | Server data plus pure formatting and sorting helpers |
| `app.js` | Table rendering and browser interactions |

## Update server data

Edit the `SERVERS` array in `logic.js`, then refresh the page. Each entry has this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

`uptimeDays` and `memoryMB` should be numbers so that those columns sort correctly. The server count is updated automatically from this array.

## Development notes

`sortServers` returns a stable, sorted copy and does not mutate `SERVERS`. The helpers can be loaded in Node for lightweight checks:

```js
const { SERVERS, formatMemory, sortServers } = require("./logic");
```

There are currently no external dependencies or automated test suite.
