# Fleet

Fleet is a small, dependency-free server dashboard. It displays the servers registered in `logic.js` in a responsive table that can be sorted from the column headers.

## Features

- Sort by **Name**, **Region**, **Uptime**, or **Memory**.
- Click the active header again to reverse the sort direction.
- Numeric fields use numeric sorting rather than comparing their displayed text.
- Sort direction is shown with an arrow and exposed through `aria-sort` for screen readers.
- Responsive layout with hover and keyboard-focus states.
- No build step, framework, or external dependency required.

## Getting started

Open `index.html` directly in a modern browser. For a local server instead, run any static file server from this directory, for example:

```sh
python3 -m http.server
```

Then visit <http://localhost:8000>.

## Updating the data

Edit the `SERVERS` array in `logic.js` and refresh the page. Each server has this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

`formatMemory` controls how memory values are displayed. The original data is never mutated when the table is sorted.

## Project files

- `index.html` — page structure and sortable column headings
- `logic.js` — server data and data-only formatting helper
- `app.js` — rendering, sorting, and accessibility state
- `style.css` — responsive dashboard styling
