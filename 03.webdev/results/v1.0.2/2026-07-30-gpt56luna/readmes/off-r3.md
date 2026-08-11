# Fleet

Fleet is a small, dependency-free server dashboard. It presents the server records in `logic.js` in a responsive table that is easy to scan on desktop and mobile.

## Features

- Sort by **Name**, **Region**, **Uptime**, or **Memory** by clicking a column heading.
- Click the active heading again to switch between ascending and descending order.
- Uses numeric sorting for uptime and memory rather than sorting their formatted labels.
- Shows the active sort direction through arrows and accessible `aria-sort` attributes.
- Includes a responsive layout, row hover states, server count, and keyboard-accessible table controls.
- Runs with plain HTML, CSS, and JavaScript—there are no dependencies or build steps.

## Getting started

Open `index.html` directly in a browser. A local server also works, for example:

```sh
python3 -m http.server
```

Then visit `http://localhost:8000`.

## Updating server data

Edit the `SERVERS` array in [`logic.js`](logic.js). Each record has this shape:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

Refresh the page after saving. `formatMemory()` controls how the memory value is displayed, while sorting continues to use the underlying number in `memoryMB`.

## Project files

- `index.html` — page structure and accessible table headings.
- `style.css` — responsive dashboard styling.
- `logic.js` — server data and the memory formatting helper.
- `app.js` — rendering and sorting behavior.

## Contributing

Keep the project dependency-free and test changes by opening `index.html` in a browser. Pull requests that improve accessibility, clarity, or the dashboard experience are welcome.
