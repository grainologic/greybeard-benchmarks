# Fleet

A sortable server status table. Open `index.html` in a browser to view.

## Usage

Edit the `SERVERS` array in `logic.js` with your server data. Each entry needs `name`, `region`, `uptimeDays`, and `memoryMB`.

Click any column header to sort by that column. Click again to reverse the sort order.

## Structure

- `logic.js`: Server data and sort logic. Runs under plain Node for testing.
- `app.js`: DOM rendering and click handling.
- `style.css`: Styling and layout.
- `index.html`: Page skeleton.
