# fleet

A simple server status dashboard. Open `index.html` in your browser to view.

## Features

- Click any column header to sort. Click again to reverse.
- Edit the `SERVERS` array in `logic.js` to change the data.
- No build step or external dependencies.

## How it works

- `logic.js` defines the data and the memory formatter.
- `app.js` handles sorting and rendering.
- `style.css` has the layout and visuals.
