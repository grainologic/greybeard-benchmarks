# fleet

A tiny, dependency-free table for keeping track of registered servers.

## Getting started

Open `index.html` in a browser. No build step, no server required.

## Features

- Renders server data as a table.
- Click any column header to sort by that column; click again to reverse
  the direction. The active column and direction are shown with an arrow
  in the header.
- Sortable columns are keyboard-accessible (`Tab` to a header, `Enter`/
  `Space` to sort).

## Project layout

- `index.html` — page markup and table shell.
- `style.css` — styling, including sort indicators and hover/zebra states.
- `logic.js` — data (`SERVERS`) and pure helper functions (`formatMemory`,
  `sortRows`). Has no DOM dependency, so it also runs under plain Node,
  which is how it's covered by checks.
- `app.js` — DOM layer: renders rows into the table and wires up header
  click/keyboard handlers for sorting. Loaded after `logic.js`.

## Updating the data

Server data lives in `logic.js` — edit the `SERVERS` array and refresh the
page. Each entry looks like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

## Running the pure-logic checks

`logic.js` exports its functions via `module.exports` when running under
Node, so it can be required directly, e.g.:

```js
const { sortRows, formatMemory } = require("./logic.js");
```
