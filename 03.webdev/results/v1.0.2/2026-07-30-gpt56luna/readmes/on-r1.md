# Fleet

A small, dependency-free server table that runs directly in a browser.

## Features

- Displays the server name, region, uptime, and memory.
- Sorts by any column. Click a header once for ascending order and again for descending order.
- Keeps numeric fields sorted by their raw values, including memory shown in GB.
- Updates the sort state with `aria-sort` and provides keyboard-accessible header buttons.
- Uses responsive layout and horizontal scrolling for narrow screens.

## Run it

Open `index.html` in a browser. No build step or server is required.

## Update the data

Edit the `SERVERS` array in `logic.js`, then reload the page. Each server has this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

`logic.js` contains the data and pure formatting and sorting helpers. `app.js` owns the DOM rendering and table interactions. `style.css` contains the layout and visual styles.
