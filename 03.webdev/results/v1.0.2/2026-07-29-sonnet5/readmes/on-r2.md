# fleet

A static table of registered servers.

## Usage

Open `index.html` in a browser. Click a column header to sort by it; click
again to reverse the direction.

## Data

Server data lives in `logic.js`, in the `SERVERS` array. Edit it and reload
the page.

## Files

- `index.html`: table markup
- `logic.js`: data and pure helpers (`formatMemory`, `sortRows`). Also runs
  under plain Node, so this is what a test would import.
- `app.js`: DOM rendering and the header click handler
- `style.css`: table styling
