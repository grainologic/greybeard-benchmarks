# fleet

A static HTML page that lists registered servers in a sortable table.
Data refreshes at deploy time (there is no live backend).

## Usage

Open `index.html` in any browser. Click column headers to sort.

## Data

Edit the `SERVERS` array in `logic.js` and refresh the page.
`formatMemory()` converts MB to a human-readable string.

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

## Files

| File       | Purpose                              |
|------------|--------------------------------------|
| `logic.js` | Data (`SERVERS`) and pure helpers    |
| `app.js`   | DOM rendering and sort interaction   |
| `style.css`| Table and page styling               |
| `index.html`| Entry point                          |

`logic.js` has no DOM dependencies and can also run under Node for checks.

## Tests

```sh
node -e "const { SERVERS, formatMemory } = require('./logic.js'); \
  console.log(SERVERS.length, 'servers, e.g.', formatMemory(SERVERS[0].memoryMB));"
```
