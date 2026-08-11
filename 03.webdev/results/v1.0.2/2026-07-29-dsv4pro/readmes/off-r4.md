# fleet

A dead-simple server inventory table. Open `index.html` in a browser —
that's it. No build step, no framework, no dependencies.

## Features

- **Sortable columns** — click a header to sort; click again to reverse.
- **Responsive, readable table** with zebra stripes and hover highlights.
- **Plays nice with Node** — `logic.js` exports `SERVERS`, `formatMemory`,
  and `sortServers` so you can exercise the data helpers outside the browser.

## Project structure

| File        | Purpose |
|-------------|---------|
| `index.html` | Markup shell |
| `logic.js`   | Data (`SERVERS` array), `formatMemory()`, `sortServers()` |
| `app.js`     | DOM rendering, sort state, click handlers |
| `style.css`  | All visual styling |

## Editing the data

Change the `SERVERS` array in `logic.js` and reload the page. Each server
object looks like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

## Running checks

`logic.js` can be required from a Node test runner — no DOM needed:

```js
const { SERVERS, formatMemory, sortServers } = require("./logic.js");
```
