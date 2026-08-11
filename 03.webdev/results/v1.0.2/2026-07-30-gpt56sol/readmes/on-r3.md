# Fleet

Fleet is a static server inventory table. It displays each server's region, uptime, and memory allocation.

## Features

- Sort by any column. Click a heading once for ascending order and again for descending order.
- Sticky column headings while the table scrolls.
- Keyboard-accessible sorting controls and screen-reader sort state.
- Responsive table layout for narrow screens.

## Run it

Open `index.html` in a browser. The app uses plain HTML, CSS, and JavaScript, so it has no build step.

## Server data

Edit the `SERVERS` array in `logic.js`, then refresh the page. Each entry has four fields:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

`uptimeDays` and `memoryMB` are numbers. Keeping them numeric makes those columns sort by value instead of displayed text.

## Check it

Run the sorting check with Node.js:

```sh
node --test
```

## Files

- `index.html`: page and table markup
- `style.css`: layout and table styles
- `logic.js`: server data, memory formatting, and sorting
- `logic.test.js`: sorting check
- `app.js`: table rendering and click handling
