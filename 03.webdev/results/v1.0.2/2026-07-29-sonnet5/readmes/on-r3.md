# fleet

A static table of registered servers. No build step, no framework: open
`index.html` in a browser.

## Files

- `logic.js` - the `SERVERS` data array, column definitions, and the
  `formatMemory` / `sortServers` helpers. Has no DOM code, so it also runs
  under plain `node` (`node -e "require('./logic.js')"`).
- `app.js` - renders the table from `logic.js` and wires up click-to-sort
  on the column headers.
- `index.html`, `style.css` - markup and styling.

## Sorting

Click a column header to sort by that column; click again to reverse the
direction. The active column shows an arrow (up for ascending, down for
descending); unsorted columns show a neutral double-headed arrow. Headers
are keyboard-focusable and respond to Enter/Space, and set `aria-sort` for
screen readers.

## Updating the data

Edit the `SERVERS` array in `logic.js` and reload the page. Each entry
needs `name`, `region`, `uptimeDays`, and `memoryMB`.

Adding a column means adding an entry to `COLUMNS` in `logic.js` (with a
`key` function used for sorting and a `format` function used for display)
and adding the matching field to each row in `SERVERS`. `app.js` and the
table markup read `COLUMNS` directly, so no other changes are needed.
