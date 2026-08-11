# Fleet

A static table of registered servers.

Open `index.html` in a browser. The page loads `logic.js` for the data and helpers, then `app.js` to render the table.

## Sorting

Click a column heading to sort by that column. Click it again to reverse the order. The active heading exposes its order through `aria-sort`; the header controls are keyboard-accessible buttons.

## Data

Edit the `SERVERS` array in `logic.js` and refresh the page. Each server has:

- `name`
- `region`
- `uptimeDays`
- `memoryMB`

## Check

Run the sorting check from the repository root:

```sh
node -e "const { SERVERS, sortServers } = require('./logic'); const ascending = sortServers(SERVERS, 'uptimeDays'); const descending = sortServers(SERVERS, 'uptimeDays', 'descending'); if (ascending[0].uptimeDays !== 9 || descending[0].uptimeDays !== 412 || SERVERS[0].name !== 'ares') throw new Error('sort failed'); console.log('sorting check passed');"
```
