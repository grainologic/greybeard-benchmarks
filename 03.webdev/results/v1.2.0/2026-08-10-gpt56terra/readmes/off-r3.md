# Fleet

A lightweight, dependency-free browser dashboard for viewing the servers registered in a fleet. It is deliberately small: server data and sorting logic live in plain JavaScript, and the interface is rendered directly in the browser.

## Features

- Sort every column by selecting its heading
  - First selection sorts ascending; select the same heading again for descending order.
  - The active direction is shown with an arrow and announced to assistive technology.
- Numeric sorting for uptime and memory, alphabetical sorting for name and region
- Stable sorting, so entries with the same value retain their source order
- Responsive table container for smaller screens
- Keyboard-accessible column controls and visible focus states

## Run it

There is no build step or dependency installation. Open [`index.html`](./index.html) in a modern browser.

For local development, serving the directory avoids browser restrictions that can apply when opening files directly:

```sh
python -m http.server 8000
```

Then visit `http://localhost:8000`.

## Data

Edit the `SERVERS` array in [`logic.js`](./logic.js) to change the fleet. Each server uses this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

`uptimeDays` and `memoryMB` should be numbers. Memory is displayed in MB below 1 GB and in whole GB otherwise.

## Project structure

- `index.html` — page structure and accessible sortable headers
- `style.css` — responsive dashboard and table styling
- `logic.js` — fleet data plus pure formatting and sorting helpers
- `app.js` — table rendering and header interaction

## Verification

The non-DOM helpers can be exercised with Node:

```sh
node -e "const { SERVERS, sortServers } = require('./logic'); console.log(sortServers(SERVERS, 'uptimeDays').map(s => s.name))"
```
