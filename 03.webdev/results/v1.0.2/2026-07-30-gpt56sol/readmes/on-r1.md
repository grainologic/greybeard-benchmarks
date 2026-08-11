# Fleet

Fleet is a static server inventory table. It shows each server's name, region, uptime, and memory from the deployment snapshot in `logic.js`.

## Use it

Open `index.html` in a browser. No build step or dependencies are required.

Click a column heading to sort its values in ascending order. Click it again to reverse the order. Text columns sort alphabetically; uptime and memory sort numerically. The header row stays visible while a long table scrolls.

## Update the data

Edit the `SERVERS` array in `logic.js`, then reload the page:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Memory values are stored in megabytes and displayed in gigabytes when they are at least 1024 MB.

## Files

- `index.html`: page structure and sortable column controls
- `app.js`: table rendering and browser interactions
- `logic.js`: server data, formatting, and sorting
- `style.css`: layout and table styles
- `logic.test.js`: tests for formatting and sorting

## Check it

Run the tests with Node.js 18 or newer:

```sh
node --test logic.test.js
```
