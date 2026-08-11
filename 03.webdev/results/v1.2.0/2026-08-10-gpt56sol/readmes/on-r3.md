# Fleet

Fleet is a static server inventory table. It shows each server's name, region, uptime, and memory. Select a column heading to sort in ascending order, then select it again to reverse the order. Numeric columns sort by raw values, so memory order stays correct when values are displayed in GB.

## Run it

Open `index.html` in a browser. The app has no build step or dependencies.

Server records are in the `SERVERS` array in `logic.js`:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Edit the array and refresh the page to update the table.

## Check the data helpers

The data and sorting functions can run in Node.js:

```sh
node -e "const { SERVERS, sortServers } = require('./logic'); console.log(sortServers(SERVERS, 'uptimeDays', 'ascending'))"
```

The interface uses plain HTML, CSS, and JavaScript. `app.js` handles the table UI, while `logic.js` holds data and browser-independent helpers.
