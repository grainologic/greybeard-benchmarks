# Fleet

Fleet is a small, dependency-free server inventory dashboard. It renders a static server list in a responsive table and lets users sort every column without reloading the page.

## Features

- Sort by name, region, uptime, or memory
- Click an active heading again to reverse the sort direction
- Correct numeric sorting for uptime and memory (rather than sorting displayed text)
- Visible sort indicators and accessible `aria-sort` state
- Keyboard-operable column controls
- Responsive horizontal scrolling on narrow screens
- Stable sorting that does not modify the source data
- No build step, framework, or runtime dependency

## Run locally

Open `index.html` directly in a modern browser, or serve the directory with any static file server. For example:

```sh
python -m http.server 8000
```

Then visit <http://localhost:8000>.

## Using the table

Select a column heading to sort that column in ascending order. Select the same heading again to switch to descending order. Selecting a different heading starts that column in ascending order.

The up/down indicator shows the active direction. Header controls can also be reached and activated with the keyboard.

## Updating server data

Server records are defined in the `SERVERS` array in [`logic.js`](logic.js):

```js
{
  name: "ares",          // string
  region: "eu-west",     // string
  uptimeDays: 412,        // number
  memoryMB: 32768         // number
}
```

Keep `uptimeDays` and `memoryMB` numeric so those columns sort correctly. The displayed server count is calculated from the array automatically.

## Project structure

| File | Purpose |
| --- | --- |
| `index.html` | Semantic page and table markup |
| `style.css` | Responsive layout, table states, and sort indicators |
| `logic.js` | Server data, memory formatting, and pure sorting logic |
| `app.js` | Table rendering and sorting interactions |

`sortServers(rows, key, direction)` returns a stably sorted copy and never mutates `rows`. The data helpers are also exported through CommonJS, so they can be checked from Node:

```js
const { SERVERS, sortServers } = require("./logic");
const byUptime = sortServers(SERVERS, "uptimeDays", "descending");
console.log(byUptime.map((server) => server.name));
```

## Browser support

Fleet uses standard modern browser APIs, including `replaceChildren`, CSS sticky positioning, and `aria-sort`. Current releases of Chrome, Edge, Firefox, and Safari are supported.
