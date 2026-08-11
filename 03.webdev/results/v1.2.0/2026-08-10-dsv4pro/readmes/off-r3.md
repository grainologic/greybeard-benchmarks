# Fleet

A straightforward server dashboard — open it in a browser, get a sortable table of your fleet.

## Features

- **Click-to-sort columns** — click any header to sort ascending; click again to reverse.
- **Human-readable memory** — raw MB values are formatted as GB when large enough.
- **Zero dependencies** — plain HTML, CSS, and vanilla JavaScript. No build step.

## Getting started

Open `index.html` in a browser. No server or build tool required.

## Data

Edit the `SERVERS` array in `logic.js` and refresh the page.

## Files

| File        | Purpose                               |
|-------------|---------------------------------------|
| `index.html`| Page shell and table markup           |
| `style.css` | Styling, including sort indicators    |
| `logic.js`  | Server data and pure helper functions |
| `app.js`    | DOM rendering and sort behaviour      |
