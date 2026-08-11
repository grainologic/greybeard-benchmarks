# Fleet — Server Dashboard

A lightweight server fleet dashboard. Reads server data from `logic.js` and renders a sortable table in the browser.

## Features

- **Sortable columns** — click any header to sort ascending, click again for descending
- **Clean, responsive UI** — works on desktop and mobile
- **Zero dependencies** — vanilla HTML, CSS, and JavaScript
- **Pure data layer** — `logic.js` has no DOM dependencies and can also run under Node.js

## Getting Started

Open `index.html` in any modern browser.

## Data

Edit the `SERVERS` array in `logic.js`:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Refresh the page to see changes.

## Tests

The pure functions in `logic.js` can be tested from Node:

```bash
node -e "
  const { SERVERS, sortServers } = require('./logic.js');
  console.log(sortServers(SERVERS, 'uptimeDays', 'desc'));
"
```
