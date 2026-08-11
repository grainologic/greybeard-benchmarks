# Fleet — Server Dashboard

A lightweight, vanilla JavaScript server monitoring dashboard. View your fleet at a glance with an interactive, sortable table.

## Features

- **Sortable columns** — Click any column header to sort by that column. Click again to reverse direction.
- **No dependencies** — Pure HTML, CSS, and JavaScript. No frameworks, no build steps.
- **Clean, modern UI** — Responsive design with smooth interactions and hover effects.
- **Easy to customize** — All data is in one place. Modify `logic.js` to change servers or formatting.

## Quick Start

1. Open `index.html` in your browser
2. Click column headers to sort the table
3. Edit the `SERVERS` array in `logic.js` to add/remove/update servers

## Project Structure

- **index.html** — Page structure and table markup
- **app.js** — Sorting logic and DOM rendering
- **logic.js** — Server data and utility functions (also works with Node.js)
- **style.css** — Styling and layout

## Sorting

Click any column header to sort by that column. Click again to reverse the sort direction. The current sort direction is indicated by an arrow (↑/↓) next to the column name.

## Formatting

Server memory is automatically formatted as GB or MB in the Memory column. Edit the `formatMemory()` function in `logic.js` to customize this behavior.
