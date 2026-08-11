# Fleet

A small, dependency-free server inventory page. It displays the servers defined in `logic.js` and lets you sort the table by any column.

## Features

- Sort by name, region, uptime, or memory by selecting a column heading.
- Select the active heading again to reverse its order.
- Visual sort indicators and `aria-sort` state for assistive technology.
- Keyboard-accessible sort controls and an announcement when the order changes.
- Responsive table container for narrow screens.
- No build step, framework, or external runtime dependencies.

## Run locally

Open [`index.html`](./index.html) in a modern browser. For local development, serving the directory through any static file server is also fine:

```sh
python -m http.server 8000
```

Then visit `http://localhost:8000`.

## Project structure

| File | Purpose |
| --- | --- |
| `index.html` | Page structure and accessible table headings. |
| `style.css` | Responsive layout, table styling, and sort indicators. |
| `logic.js` | Server data plus the framework-free `formatMemory` and `sortServers` helpers. |
| `app.js` | DOM rendering, sort state, and header interactions. |

## Updating the inventory

Edit the `SERVERS` array in [`logic.js`](./logic.js). Each entry uses this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768,
}
```

Refresh the page after changing the data. Sorting always works from the original inventory, so it does not mutate the `SERVERS` array.

## Sorting behavior

Text columns are compared case-insensitively; uptime and memory are compared as numbers. A newly selected column starts in ascending order, and selecting it again switches between ascending and descending order. Equal values retain their original inventory order.
