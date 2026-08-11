# Fleet

Fleet is a small, dependency-free server dashboard. It displays the registered server name, region, uptime, and memory in a responsive data table.

## Features

- Sort by any column by selecting its heading
- Correct numeric sorting for uptime and memory
- Repeatedly select a heading to switch between ascending and descending order
- Keyboard-accessible controls and screen-reader sort announcements
- Sticky table headings and a scrollable table for larger fleets
- Responsive light and dark themes
- No framework, package install, or build step

## Run locally

Open `index.html` in a browser. Because the project has no external dependencies, it can also be served by any static file server, for example:

```sh
python -m http.server 8000
```

Then visit <http://localhost:8000>.

## Server data

The fleet is defined by the `SERVERS` array in [`logic.js`](logic.js):

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

Add or edit entries there, then refresh the page. Memory is stored in megabytes and displayed in gigabytes when appropriate.

## Project structure

- `index.html` — page structure and accessible table headings
- `style.css` — responsive table and page styling
- `logic.js` — server data, memory formatting, and pure sorting logic
- `app.js` — table rendering and sort interactions

## Sorting behavior

The first selection of a column sorts it in ascending order. Selecting the same column again toggles descending order. Text sorting is case-insensitive and numeric columns use their underlying values rather than formatted display text. The sorting helper returns a new array and does not modify `SERVERS`.
