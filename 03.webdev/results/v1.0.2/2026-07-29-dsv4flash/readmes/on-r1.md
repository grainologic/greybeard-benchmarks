# Fleet

A one-page server inventory table. Open `index.html` in a browser to see it.

Server records live in `logic.js` in the `SERVERS` array. Edit the array and
refresh the page.

Columns are sortable: click a header to sort ascending, click again to sort
descending.

## Check

Run `node logic.js` to verify the data and helpers load without errors. There is
no test runner; the file exports its symbols and the check confirms they are
present.

```sh
node -e "const m = require('./logic.js'); console.log('ok', m.SERVERS.length, 'servers')"
```
