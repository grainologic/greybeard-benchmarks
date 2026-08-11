# Fleet

A small, dependency-free server inventory page. It displays the servers defined in `logic.js` and lets users sort the table by name, region, uptime, or memory.

## Features

- Click any column heading to sort ascending; click it again to reverse the order.
- Clear arrow indicators show the active column and sort direction.
- Keyboard-accessible sort controls with screen-reader sort state.
- Stable sorting: rows with the same value retain their previous order.
- Responsive table container for narrow screens.

## Run it

There is no build step or dependency installation required. Open `index.html` in a browser:

```text
index.html
```

For local development, you can also serve the directory with any static file server, for example:

```sh
python -m http.server
```

Then visit the URL printed by the command.

## Update the inventory

Edit the `SERVERS` array in [`logic.js`](logic.js). Each server needs these fields:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768,
}
```

Memory is stored in megabytes and is formatted for display by `formatMemory`.

## Project layout

- [`index.html`](index.html) — page structure and sortable column controls
- [`style.css`](style.css) — responsive table styling
- [`logic.js`](logic.js) — server data plus DOM-free formatting and sorting helpers
- [`app.js`](app.js) — table rendering and click handling

## Reusing the sort helper

`sortServers(servers, column, direction)` in `logic.js` returns a new sorted array and does not mutate the input. Valid columns are `name`, `region`, `uptimeDays`, and `memoryMB`; directions are `ascending` and `descending`.
