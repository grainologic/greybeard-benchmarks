# Fleet

A small, framework-free server dashboard. Fleet renders the servers defined in `logic.js` and provides a clean, responsive table for scanning their current region, uptime, and memory.

## Features

- Sortable columns for **Name**, **Region**, **Uptime**, and **Memory**
- Click a heading once for ascending order and again to reverse it
- Accessible sort buttons with `aria-sort` state and visible keyboard focus
- Stable sorting, so rows with equal values retain their original order
- Responsive layout with hover states, numeric alignment, and a live server count
- No build step or dependencies

## Run locally

Open `index.html` directly in a modern browser. For a local server (useful when adding other assets), run:

```sh
python3 -m http.server
```

Then visit <http://localhost:8000>.

## Update the data

Edit the `SERVERS` array in [`logic.js`](logic.js). Each server has this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

Refresh the page after saving. Memory values are stored in MB and displayed as GB when they are at least 1024 MB.

## Project layout

- `index.html` — page structure and sortable table headings
- `logic.js` — server data and formatting helpers (also usable from Node)
- `app.js` — rendering, sorting, and table interaction
- `style.css` — responsive dashboard styling

## Contributing

Changes are welcome. Keep the project dependency-free and verify the dashboard by opening `index.html` in a browser before submitting a pull request.
