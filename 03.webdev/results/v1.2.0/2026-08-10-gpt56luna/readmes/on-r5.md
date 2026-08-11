# Fleet

A small, dependency-free server dashboard. Open `index.html` in a browser to view the registered servers.

## Features

- Sort by name, region, uptime, or memory by selecting a column header.
- Select the same header again to reverse its sort order.
- Keyboard-accessible sort buttons with `aria-sort` state.
- Server data is kept in the `SERVERS` array in `logic.js`.

## Files

- `index.html` contains the page and table headings.
- `logic.js` contains the server data, memory formatter, and sorting helper.
- `app.js` renders rows and connects the sortable headers.
- `style.css` contains the responsive table layout and visual styling.

## Local use

Open `index.html` directly. No install step or build tool is required.

To change the table data, edit `SERVERS` in `logic.js`, then reload the page.
