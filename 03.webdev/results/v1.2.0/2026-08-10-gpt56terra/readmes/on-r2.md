# fleet

A static table of registered servers.

## Run

Open `index.html` in a browser. The page has no build step or dependencies.

## Sort the table

Select a column heading to sort by that column. Select the active heading again to reverse the order. The active heading shows `[asc]` or `[desc]`.

## Data

Edit the `SERVERS` array in `logic.js`, then refresh the browser. Each server has these fields:

- `name`
- `region`
- `uptimeDays`
- `memoryMB`

`logic.js` also contains the formatting and sorting helpers. `app.js` renders the table and attaches header controls.

## Check

Run the sorting check with Node:

```sh
node -e "const assert = require('node:assert/strict'); const { SERVERS, sortServers } = require('./logic'); assert.equal(sortServers(SERVERS, 'uptimeDays', 'ascending')[0].name, 'cronus'); assert.equal(sortServers(SERVERS, 'memoryMB', 'descending')[0].name, 'cronus'); console.log('sorting check passed')"
```
