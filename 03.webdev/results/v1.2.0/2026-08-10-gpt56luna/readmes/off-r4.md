# Fleet

Fleet is a small, dependency-free server dashboard. It displays the servers registered in the project and lets you quickly scan and sort their operational details.

## Features

- Sort by **Name**, **Region**, **Uptime**, or **Memory** by selecting a column heading.
- Select the same heading again to switch between ascending and descending order.
- Numeric columns use numeric sorting rather than sorting their formatted text.
- Stable sorting keeps rows with equal values in their original order.
- Responsive layout with a horizontally scrollable table on small screens.
- Accessible table headings with keyboard-focusable controls and `aria-sort` state.
- No build step, dependencies, or framework required.

## Getting started

Open `index.html` directly in a browser. For a local server (useful if your browser restricts local files), run any static file server from this directory, for example:

```sh
python3 -m http.server
```

Then visit <http://localhost:8000>.

## Updating the data

Server data is defined in the `SERVERS` array in [`logic.js`](logic.js). Each server has this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

Update the array and reload the page. `formatMemory` controls how memory values are displayed, while the table continues to sort using the raw `memoryMB` number.

## Project files

- `index.html` — page structure and sortable table headings
- `logic.js` — server data and DOM-independent formatting helper
- `app.js` — rendering and sorting behavior
- `style.css` — responsive dashboard styling

## Development

The data helpers can be loaded with Node.js for lightweight checks:

```sh
node -e 'const { SERVERS, formatMemory } = require("./logic"); console.log(SERVERS.length, formatMemory(2048))'
```
