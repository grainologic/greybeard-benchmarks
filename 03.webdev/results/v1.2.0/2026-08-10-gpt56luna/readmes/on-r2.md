# Fleet

A small, dependency-free server table built with plain HTML, CSS, and JavaScript.

## Features

- Sort by name, region, uptime, or memory by clicking a column heading.
- Click the active heading again to reverse its sort order.
- Numeric fields sort numerically, while names and regions use locale-aware natural sorting.
- Sort controls expose their current direction to screen readers.
- The layout works on narrow screens with a horizontally scrollable table.

## Run it

Open `index.html` in a browser. There is no build step or package installation.

## Change the data

Edit the `SERVERS` array in `logic.js`, then reload the page. Each server has this shape:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

`formatMemory` displays memory in GB when the value is at least 1024 MB.
