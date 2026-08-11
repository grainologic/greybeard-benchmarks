# Fleet

A small, dependency-free server dashboard. Fleet renders the server list from a local JavaScript data file and provides a clean, responsive table for quickly scanning the fleet.

## Features

- Sortable columns for name, region, uptime, and memory
- Click the active column again to reverse its sort direction
- Numeric sorting for uptime and memory (rather than sorting the displayed text)
- Accessible table controls with keyboard focus states and `aria-sort` indicators
- Responsive layout with a horizontally scrollable table on small screens
- No build step, framework, or external dependencies

## Run it

Open `index.html` directly in a browser. For a local web server, run one of the following from this directory:

```sh
python3 -m http.server
# then visit http://localhost:8000
```

## Update the data

Edit the `SERVERS` array in [`logic.js`](logic.js), then refresh the page. Each server has this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

`formatMemory` converts the stored megabyte value to the GB/MB label shown in the table. The table's sort logic continues to use the raw numeric values, so values sort correctly regardless of how they are displayed.

## Project files

- `index.html` — page structure and table headers
- `style.css` — dashboard styling and responsive behavior
- `logic.js` — server data and shared formatting helper
- `app.js` — rendering, sorting, and DOM interactions
