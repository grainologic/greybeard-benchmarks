# Fleet

Fleet is a small, dependency-free server dashboard. It presents the registered server list in a clean, responsive table that works by opening the HTML file directly in a browser.

## Features

- Sort by **Name**, **Region**, **Uptime**, or **Memory** by clicking a column heading.
- Click the active heading again to reverse the sort direction.
- Numeric fields use numeric sorting rather than sorting their displayed text.
- Sort indicators, an accessible sort status, keyboard-focusable controls, and a responsive layout make the table easier to scan.
- No build step, framework, or external runtime dependencies.

## Getting started

Open `index.html` in a modern browser. No server or installation is required.

To run it from a local development server instead:

```sh
python3 -m http.server
```

Then visit <http://localhost:8000>.

## Updating the fleet

The sample data is the `SERVERS` array in [`logic.js`](logic.js). Each server has this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

Edit the array and refresh the page. Memory is formatted as GB when the value is at least 1024 MB; smaller values remain in MB.

## Project files

- `index.html` — page structure and table headings
- `style.css` — dashboard layout and responsive visual styling
- `logic.js` — server data, formatting, and the pure sorting helper
- `app.js` — table rendering and interactive sort controls

## Development

The sorting helper can be exercised without a browser:

```sh
node -e 'const { SERVERS, sortServers } = require("./logic.js"); console.log(sortServers(SERVERS, "uptimeDays").map(s => s.name))'
```
