# Fleet

Fleet is a static server inventory table. It shows each server's name, region, uptime, and memory allocation.

## Use

Start a local web server in this directory:

```sh
python -m http.server 8000
```

Open <http://localhost:8000>. There is no build step or package install.

Click a column heading to sort it in ascending order. Click it again for descending order. Sorting uses the underlying numeric values for uptime and memory, so formatted memory labels do not affect their order. Column headings are also keyboard accessible.

## Data

Edit the `SERVERS` array in `logic.js`:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Memory is stored in megabytes and displayed in gigabytes at 1024 MB or above. Refresh the page after changing the data.

## Files

- `index.html`: page and table structure
- `style.css`: responsive table styling
- `logic.js`: server data, formatting, and sorting
- `app.js`: rendering and header interactions

## Check the data helpers

The helpers can run directly in Node:

```sh
node -e "const { SERVERS, sortServers } = require('./logic'); console.log(sortServers(SERVERS, 'uptimeDays'))"
```
