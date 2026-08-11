# Fleet

Fleet is a small, dependency-free server dashboard. It renders the server inventory from `logic.js` in a responsive table that can be sorted from the browser.

## Features

- Sort by **Name**, **Region**, **Uptime**, or **Memory** by clicking a column heading.
- Click the active heading again to reverse the sort direction.
- Correct numeric sorting for uptime and memory values (rather than sorting their formatted labels).
- Accessible sort controls with keyboard focus states, `aria-sort` metadata, and a live sort announcement.
- Responsive layout with horizontal scrolling on narrow screens and a row count summary.
- No build step, dependencies, or framework required.

## Getting started

Open `index.html` directly in a browser. For local development, any static web server works, for example:

```sh
python3 -m http.server
```

Then visit <http://localhost:8000>.

## Updating the inventory

Edit the `SERVERS` array in `logic.js` and refresh the page. Each server has this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

`logic.js` contains the data and formatting helper and intentionally has no DOM dependencies, so it can also be loaded by plain Node-based checks. `app.js` owns table rendering and sorting; `style.css` contains the presentation layer.

## Project files

| File | Purpose |
| --- | --- |
| `index.html` | Page structure and sortable table headings |
| `logic.js` | Server data and memory formatting |
| `app.js` | Rendering, sorting, and accessibility state |
| `style.css` | Responsive dashboard styling |
