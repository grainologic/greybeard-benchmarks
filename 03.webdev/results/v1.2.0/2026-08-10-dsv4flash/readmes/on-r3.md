# fleet

A static server dashboard: one page, one table, no build step, no dependencies,
no server. Open `index.html` in a browser.

## Data

Edit the `SERVERS` array in `logic.js` and refresh the page. Each entry is:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Memory displays as GB (rounded) at 1024 MB or more, else MB.

## Sorting

Click a column header to sort ascending, click again for descending. The active
header shows an arrow. Sorting compares raw values: `uptimeDays` and `memoryMB`
numerically, names and regions as strings. Equal values keep their array order,
and the table starts in the order of the `SERVERS` array.

## Checks

`logic.js` is DOM-free and runs under plain node:

```
node -e "const { SERVERS, sortServers } = require('./logic'); console.log(sortServers(SERVERS, 'memory').map(s => s.name))"
```
