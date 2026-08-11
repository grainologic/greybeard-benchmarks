# fleet

A minimal server registry dashboard that renders a static table of servers
at deploy time. No backend, no build step — just HTML, CSS, and vanilla JS.

## Usage

Open `index.html` in any modern browser.

## Data

Server records live in `logic.js` inside the `SERVERS` array:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Edit the array and refresh the page to see changes.

`logic.js` is intentionally DOM‑free and can also be `require()`d from Node.js
for testing or checks.

## Module overview

| File        | Purpose                                 |
|-------------|-----------------------------------------|
| `logic.js`  | Data (`SERVERS`) and pure helpers (`formatMemory`). No DOM, Node‑friendly. |
| `app.js`    | DOM rendering, sort state, click handlers on table headers. |
| `style.css` | Minimal, responsive table styling.      |
| `index.html`| Entry point — loads the scripts above.  |

## Sorting

Click any column header to sort ascending; click the same header again to
toggle descending. The active sort column is indicated with an arrow (↑ / ↓).

## Tests / checks

```sh
node -e "const { SERVERS, formatMemory } = require('./logic.js'); console.log(SERVERS.length, 'servers');"
```

## License

MIT
