# Fleet

Fleet is a small, dependency-free server inventory dashboard. It displays server name, region, uptime, and memory in a responsive data table.

## Features

- Sort any column by selecting its heading
- Toggle between ascending and descending order
- Correct numeric sorting for uptime and memory (rather than sorting their displayed text)
- Stable ordering when values are equal
- Keyboard-accessible controls and screen-reader sort announcements
- Responsive table layout with clear row and focus states
- No framework, package install, or build step

## Run locally

Open `index.html` in a modern browser. Because the app has no external dependencies, it also works directly from the filesystem.

Alternatively, serve the directory with any static file server, for example:

```sh
python -m http.server 8000
```

Then visit <http://localhost:8000>.

## Editing server data

Server records are defined in the `SERVERS` array in `logic.js`:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

`uptimeDays` and `memoryMB` should be numbers so those columns sort numerically. Memory is stored in megabytes and formatted for display automatically. The server count updates from the array length.

## Project structure

- `index.html` — page structure and accessible table headings
- `style.css` — responsive layout and table presentation
- `logic.js` — server data, memory formatting, and pure sorting logic
- `app.js` — rendering, sort state, and user interaction

## Sorting behavior

The initial view follows the order of `SERVERS`. Selecting a heading sorts that column in ascending order; selecting the same heading again reverses it. Selecting a different heading starts that column in ascending order. The source `SERVERS` array is never mutated.

## Browser support

Fleet uses standard modern browser APIs, including `replaceChildren`, `closest`, and `Intl`-backed `localeCompare`. Current versions of Chrome, Edge, Firefox, and Safari are supported.
