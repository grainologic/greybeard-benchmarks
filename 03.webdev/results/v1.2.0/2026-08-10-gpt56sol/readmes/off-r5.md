# Fleet

A small, dependency-free server inventory dashboard. Fleet displays server name, region, uptime, and memory in a responsive, sortable table.

## Features

- Sort any column by clicking its header
- Toggle between ascending and descending order
- Correct numeric sorting for uptime and memory (using the raw values, not display text)
- Stable sorting that does not mutate the source data
- Keyboard-accessible controls and screen-reader sort announcements
- Responsive table layout with no framework or build step

## Run locally

Open `index.html` directly in a modern browser, or serve the directory with any static file server. For example:

```sh
python -m http.server 8000
```

Then visit <http://localhost:8000>.

## Data

Server records are stored in the `SERVERS` array in [`logic.js`](logic.js):

```js
{
  name: "ares",          // string
  region: "eu-west",    // string
  uptimeDays: 412,       // number
  memoryMB: 32768        // number
}
```

Edit the array and refresh the page to update the table. Memory is stored in megabytes and formatted as gigabytes where appropriate.

## Project structure

- [`index.html`](index.html) — page structure and accessible column controls
- [`style.css`](style.css) — responsive table and dashboard styling
- [`logic.js`](logic.js) — server data, memory formatting, and pure sorting logic
- [`app.js`](app.js) — table rendering, sort state, and DOM events

`logic.js` also exports `SERVERS`, `formatMemory`, and `sortServers` when loaded in Node.js, which makes the data helpers straightforward to test without a browser.

## Sorting behavior

A column starts in ascending order on its first click. Clicking the same header again reverses the direction; clicking another header starts that column in ascending order. Text sorting is case-insensitive and numeric fields are compared as numbers.
