# Fleet

Fleet is a static server inventory table. It shows each server's name, region, uptime, and memory.

## Use

Open `index.html` in a browser. No build step or web server is required.

Click a column heading to sort its values in ascending order. Click the same heading again to reverse the order. Sorting memory and uptime uses their numeric values.

## Data

Edit the `SERVERS` array in `logic.js`, then refresh the page. Each entry has this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

`uptimeDays` and `memoryMB` are numbers. Memory is displayed in GB when it is at least 1024 MB.

## Check

Run the logic tests with Node.js:

```sh
node --test logic.test.js
```
