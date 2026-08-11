# fleet

A single-page table of registered servers, with sortable columns.

## Running it

Open `index.html` in a browser. No build step, no server.

## Sorting

Click a column header to sort by that column. Click it again to reverse the
direction. The active column and direction show as an arrow in the header.

## Files

- `index.html`: page structure and the table's column headers
- `logic.js`: the `SERVERS` data array and pure formatting helpers. Runs
  under plain node too, no DOM required.
- `app.js`: renders rows and wires up header clicks for sorting
- `style.css`: table and sort-indicator styling

## Editing the data

Add or edit entries in the `SERVERS` array in `logic.js`, then reload the
page.
