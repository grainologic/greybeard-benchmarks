# Fleet

A static table of registered servers. Open `index.html` in a browser.

## Sort the table

Click a column heading to sort it. The first click sorts ascending; click the same heading again for descending order. The active heading shows its direction and exposes it through `aria-sort`.

## Data

Edit `SERVERS` in `logic.js`, then refresh the page. Each row has:

- `name`
- `region`
- `uptimeDays`
- `memoryMB`

Memory is stored in megabytes and displayed as MB or rounded GB.

## Check the sorting helper

```sh
node -e "const { SERVERS, sortServers } = require('./logic'); console.log(sortServers(SERVERS, 'uptimeDays', 'ascending').map(({ name }) => name).join(', '))"
```
