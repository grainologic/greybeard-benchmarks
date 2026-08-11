# Fleet

A small, dependency-free server dashboard. It renders the server list from `logic.js` and lets you sort it by any column.

## Use it

Open `index.html` in a browser. Click a column heading to sort ascending. Click it again to reverse the order. The current direction is shown by the arrow and exposed through the table's accessible sort state.

## Edit the data

Change the `SERVERS` array in `logic.js`, then reload the page:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

`uptimeDays` and `memoryMB` sort numerically. Names and regions sort alphabetically. Equal values keep their original order.

## Files

- `index.html` contains the page and table headings.
- `logic.js` contains the data, memory formatter, and sorting helper.
- `app.js` connects the headings to rendering.
- `style.css` contains the layout and responsive table styling.

The project has no build step or dependencies.

## Check the sorting helper

```sh
node - <<'NODE'
const { SERVERS, sortRows } = require('./logic.js');
console.log(sortRows(SERVERS, 'uptimeDays').map(({ name }) => name));
NODE
```
