# fleet

A single static page that lists the fleet's servers in a sortable table. No build step, no dependencies.

## Run

Open `index.html` in a browser.

## Data

Server records live in the `SERVERS` array in `logic.js`. Edit it and refresh the page.

## Sorting

Click a column header to sort by that column; click again to reverse. Uptime and Memory sort by their raw numeric values, not the formatted text. The active sort is marked on the header and exposed via `aria-sort`.

## Checks

`logic.js` is DOM-free and runs under plain node, so the data and helpers can be exercised from a shell:

    node -e "require('./logic.js')"
