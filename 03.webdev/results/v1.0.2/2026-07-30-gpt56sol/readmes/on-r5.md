# Fleet

Fleet is a static server inventory table. It shows each server's name, region, uptime, and memory.

## Use

Open `index.html` in a browser. The page has no build step or runtime dependencies.

Click a column heading to sort its values in ascending order. Click the same heading again to reverse the order. Text columns sort alphabetically; uptime and memory sort numerically. Column headings are keyboard accessible and report the current order to assistive technology.

## Data

Edit the `SERVERS` array in `logic.js`, then refresh the page:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Memory is stored in megabytes and displayed in gigabytes when it is at least 1024 MB.

## Files

- `index.html`: page structure and sortable column controls
- `style.css`: table layout and responsive styles
- `logic.js`: server data, formatting, and sorting
- `app.js`: table rendering and click handling

## Check the data helpers

The pure helpers in `logic.js` can run under Node.js. This command checks numeric sorting without changing the browser page:

```sh
node -e "const {SERVERS,sortServers}=require('./logic'); console.log(sortServers(SERVERS,'memoryMB').map(s=>s.name))"
```

Expected output:

```text
[ 'eos', 'boreas', 'dione', 'ares', 'cronus' ]
```
