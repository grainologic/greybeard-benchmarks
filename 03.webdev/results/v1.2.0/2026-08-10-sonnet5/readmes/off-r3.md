# fleet

A tiny, dependency-free dashboard for a static list of servers. It's just
HTML, CSS, and vanilla JS — open `index.html` in a browser and you're done.

## Features

- Renders server data from a plain JS array into a table
- Click any column header to sort by that column; click again to reverse
  the direction (ascending/descending, with an arrow indicator)
- No build step, no framework, no dependencies

## Running it

Just open `index.html` in a browser. If your browser is picky about
loading local scripts, serve the folder instead:

```sh
npx http-server .
# or
python3 -m http.server
```

## Project layout

| File         | Purpose                                                              |
|--------------|-----------------------------------------------------------------------|
| `index.html` | Page markup and table structure                                      |
| `style.css`  | Styling for the page and table                                       |
| `logic.js`   | The `SERVERS` data array plus pure helper functions (formatting, sorting). No DOM code, so it also runs under plain Node. |
| `app.js`     | DOM layer — renders rows, wires up sortable column headers, tracks sort state |

## Editing the data

Server data lives in `logic.js`, in the `SERVERS` array:

```js
const SERVERS = [
  { name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 },
  // ...
];
```

Add, remove, or edit entries and refresh the page — no build step needed.

## Sanity-checking `logic.js`

Since `logic.js` has no DOM dependency, you can exercise it directly with
Node, e.g.:

```sh
node -e "console.log(require('./logic.js').sortServers(require('./logic.js').SERVERS, 'uptimeDays', 'desc'))"
```
