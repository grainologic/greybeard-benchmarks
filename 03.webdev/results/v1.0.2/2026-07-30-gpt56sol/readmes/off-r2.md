# Fleet

Fleet is a small, dependency-free server inventory page. It displays each registered server's name, region, uptime, and memory in a responsive data table.

## Features

- Sort any column by selecting its heading
- Reverse the sort by selecting the same heading again
- Type-aware sorting: uptime and memory sort numerically, while names and regions sort as text
- Sticky headings and a scrollable table for larger inventories
- Keyboard-accessible controls, visible focus states, and screen-reader sort announcements
- Responsive layout with no framework or build step

## Run locally

Open `index.html` directly in a modern browser. You can also serve the directory with any static file server, for example:

```sh
python -m http.server 8000
```

Then visit <http://localhost:8000>.

## Managing server data

Server records are stored in the `SERVERS` array in [`logic.js`](logic.js):

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

Add or edit records there, then refresh the page. Keep `uptimeDays` and `memoryMB` numeric so those columns sort correctly. The server count in the header is updated automatically.

## Project structure

- `index.html` — page structure and accessible table headings
- `style.css` — responsive layout and table states
- `logic.js` — server data, memory formatting, and pure sorting logic
- `app.js` — table rendering and interaction handling

The sorting helper returns a new array rather than mutating `SERVERS`, and preserves source order when values compare equally.

## Development

There are no runtime dependencies or compilation steps. The data helpers can also be loaded from Node for lightweight checks:

```js
const { SERVERS, formatMemory, sortServers } = require("./logic");
```
