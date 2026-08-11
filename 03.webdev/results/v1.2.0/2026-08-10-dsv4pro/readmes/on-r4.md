# fleet

Server fleet table. Open `index.html` in a browser.

## data

Edit the `SERVERS` array in `logic.js` and refresh.

Each entry: `name`, `region`, `uptimeDays`, `memoryMB`.

## sort

Click a column header to sort by that column. Click again to reverse.

## checks

```sh
node -e "const {SERVERS, formatMemory, sortServers} = require('./logic.js'); console.log(sortServers(SERVERS, 'uptimeDays', false));"
```
