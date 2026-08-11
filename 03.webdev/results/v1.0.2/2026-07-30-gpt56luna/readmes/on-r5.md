# Fleet

A small, framework-free server dashboard. It renders the server list from `logic.js` and sorts it in the browser.

## Features

- Sort by name, region, uptime, or memory.
- Click a column heading to sort ascending; click it again to reverse the order.
- Numeric fields use their raw values for sorting, so formatted memory values sort correctly.
- Keyboard users can reach and activate every sort control.
- Responsive layout with a scrollable table on narrow screens.

## Run it

Open `index.html` in a browser. No build step or server is required.

## Change the data

Edit the `SERVERS` array in `logic.js`, then reload the page. Each server has this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

`logic.js` contains the data and formatting helper. `app.js` owns rendering and sorting. `style.css` contains the layout and table styling.
