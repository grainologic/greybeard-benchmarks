# Fleet

A small, framework-free server dashboard. Fleet displays the servers registered in `logic.js` in a clean, responsive table.

## Features

- Sortable columns for name, region, uptime, and memory
- Click a column heading to sort ascending; click it again to reverse the order
- Correct numeric sorting for uptime and memory (rather than sorting the formatted text)
- Accessible sort controls with `aria-sort`, keyboard support, and a live server count
- Responsive layout with hover and focus states
- No build step or dependencies

## Getting started

Open `index.html` directly in a browser. Because this is a static app, a local server is optional:

```sh
python3 -m http.server
```

Then visit <http://localhost:8000>.

## Updating the data

Edit the `SERVERS` array in [`logic.js`](logic.js). Each server has this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

Refresh the page after saving to see the updated fleet. Memory is stored in megabytes and displayed in GB when it is at least 1,024 MB.

## Project files

- `index.html` — page structure and table headings
- `style.css` — layout, responsive styles, and table states
- `logic.js` — server data and formatting helper
- `app.js` — rendering, sorting, and table interactions

## Development

There is no compilation or package installation required. Changes can be tested by opening the page in a browser and using the column buttons with a mouse or keyboard.
