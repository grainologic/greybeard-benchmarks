# fleet

A simple, sortable server-registry dashboard that runs in the browser.

## Features

- **Sortable columns** — click any column header to sort; click again to reverse.
- **Pure HTML / CSS / JS** — no frameworks, no build step, no dependencies.
- **Plain data file** — edit `logic.js` to change the server list; the rest is just rendering.

## Getting started

Open `index.html` in a browser. That's it.

## Files

| File | Purpose |
|---|---|
| `index.html` | Page structure |
| `style.css` | Look and feel |
| `logic.js` | Server data and the `formatMemory` helper (also Node-compatible) |
| `app.js` | DOM rendering and sort logic |

## Editing the data

Open `logic.js` and edit the `SERVERS` array. Each entry is an object with:

- `name` — display name (string)
- `region` — cloud region (string)
- `uptimeDays` — days since last reboot (number)
- `memoryMB` — total RAM in MB (number)

Refresh the page after making changes.

## Contributing

PRs welcome. Keep it simple — no frameworks, no build steps.
