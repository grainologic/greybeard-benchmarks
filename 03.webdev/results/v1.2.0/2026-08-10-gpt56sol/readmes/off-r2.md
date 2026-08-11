# Fleet

Fleet is a small, dependency-free server inventory dashboard. It renders a static server list in a responsive table and supports client-side sorting without a framework or build step.

## Features

- Sort by name, region, uptime, or memory
- Toggle between ascending and descending order by selecting the same heading again
- Correct numeric sorting for uptime and memory (rather than sorting formatted text)
- Keyboard-accessible controls, visible focus states, and screen-reader sort announcements
- Responsive layout with horizontal scrolling on narrow screens
- No runtime dependencies or build tooling

## Run locally

Open `index.html` directly in a browser, or serve the directory with any static file server. For example:

```sh
python -m http.server 8000
```

Then visit <http://localhost:8000>.

## Update the data

Server records are stored in the `SERVERS` array in [`logic.js`](logic.js):

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

Use numbers for `uptimeDays` and `memoryMB` so those columns sort correctly. Memory is stored in megabytes and formatted for display automatically.

## Project structure

- `index.html` — page structure and accessible table headings
- `style.css` — responsive layout and table styling
- `logic.js` — server data plus pure formatting and sorting helpers
- `app.js` — table rendering and sorting interactions

## Sorting behavior

Selecting a column heading sorts that column in ascending order. Selecting it again reverses the order. Moving to another column starts in ascending order. Sorting is stable and does not mutate the original `SERVERS` array.

The pure helpers can also be loaded from Node for lightweight checks:

```js
const { SERVERS, formatMemory, sortServers } = require("./logic");

const byUptime = sortServers(SERVERS, "uptimeDays", "desc");
console.log(formatMemory(byUptime[0].memoryMB));
```

## Browser support

Fleet uses modern browser APIs including `Intl.Collator`, `Element.closest`, and `replaceChildren`. Current versions of Chrome, Edge, Firefox, and Safari are supported.
