# Fleet

A static table of registered servers. No framework, no build step.

## Running

Open `index.html` in a browser.

## Sorting

Click a column header to sort by it. Click the same header again to reverse
the direction. Memory sorts by megabytes, not by its displayed text, so
"64 GB" ranks above "8 GB". The active column shows an up or down arrow.

## Editing the data

Server rows live in the `SERVERS` array in `logic.js`. Edit it and refresh.

## Layout

- `logic.js`: data plus pure helpers (`formatMemory`, `sortServers`), also
  loadable under node with `require`.
- `app.js`: renders rows and wires up header-click sorting.
- `index.html`, `style.css`: markup and styling.
