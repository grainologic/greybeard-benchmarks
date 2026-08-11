# Fleet

Fleet is a static server inventory table. It shows each server's name, region, uptime, and memory.

Click a column heading to sort in ascending order. Click it again for descending order. Sorting uses the underlying numeric values for uptime and memory.

## Run

Open `index.html` in a browser. The page has no build step or dependencies.

## Update the inventory

Edit the `SERVERS` array in `logic.js`, then reload the page:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

`memoryMB` is displayed as gigabytes at 1024 MB and above. `logic.js` contains the data and sorting helpers; `app.js` renders the table and handles heading clicks.
