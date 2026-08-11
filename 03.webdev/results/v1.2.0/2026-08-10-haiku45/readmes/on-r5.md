# fleet

Server dashboard with sortable columns.

## Usage

Open `index.html` in a browser. Click any column header to sort by that column; click again to reverse the sort.

## Customizing Data

Edit the `SERVERS` array in `logic.js` with your server entries. The table refreshes on page load.

## Architecture

Three files with no dependencies:
- `logic.js`: data and formatting helpers
- `app.js`: rendering and sort state
- `style.css`: layout and styling
