# Fleet

A static table of servers registered at deploy time.

## Run

Open `index.html` in a browser. No build step or server is required.

## Sort the table

Select a column header to sort its values in ascending order. Select the active header again to reverse the order. The active column shows `^` for ascending or `v` for descending.

The header controls support keyboard focus and expose the sort direction through `aria-sort`.

## Data

Edit the `SERVERS` array in `logic.js`, then refresh the page. Each record has:

- `name`
- `region`
- `uptimeDays`
- `memoryMB`

`memoryMB` is displayed as MB below 1024 and rounded GB at 1024 or above.
