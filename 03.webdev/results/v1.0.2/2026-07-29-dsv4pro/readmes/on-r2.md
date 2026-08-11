# fleet

A single-page dashboard that shows server inventory in a sortable table.

Click any column header to sort by that column; click again to reverse direction.

## Usage

Open `index.html` in a browser.

## Data

Edit the `SERVERS` array in `logic.js` and refresh. `logic.js` has no DOM dependency and also runs under Node for testing.

## Files

| File | Purpose |
|------|---------|
| `index.html` | Page structure |
| `logic.js` | Data and the `formatMemory` helper |
| `app.js` | DOM rendering and sort logic |
| `style.css` | Layout and presentation |
