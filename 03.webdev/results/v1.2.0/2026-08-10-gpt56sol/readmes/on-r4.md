# Fleet

Fleet is a static server inventory table. It shows each server's name, region, uptime, and memory.

## Use

Open `index.html` in a browser. No build step or package install is required.

Click a column heading to sort in ascending order. Click it again for descending order. The header stays visible while long tables scroll, and keyboard users can focus and activate each heading.

## Data

Edit the `SERVERS` array in `logic.js`, then refresh the page. Each entry has this shape:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Memory is stored in megabytes and displayed in gigabytes when it is at least 1024 MB.

## Files

- `index.html`: table structure
- `style.css`: layout and table styles
- `logic.js`: server data, memory formatting, and sorting
- `app.js`: rendering and header interactions
