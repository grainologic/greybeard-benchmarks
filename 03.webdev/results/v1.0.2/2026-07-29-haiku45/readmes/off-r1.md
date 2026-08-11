# Fleet — Server Dashboard

A lightweight, fast server monitoring dashboard. No frameworks, no bloat — just clean HTML, CSS, and JavaScript.

## ✨ Features

- **Sortable columns** — click any column header to sort, click again to reverse
- **Live preview** — see server metrics at a glance (name, region, uptime, memory)
- **Zero dependencies** — vanilla JavaScript, vanilla CSS
- **Simple data management** — edit the `SERVERS` array in `logic.js` to update

## 🚀 Quick Start

1. Open `index.html` in your browser
2. Click column headers to sort by that field
3. Edit `SERVERS` in `logic.js` to add/update servers

## 📁 Project Structure

- **index.html** — Page structure
- **style.css** — Styling and animations
- **logic.js** — Server data and formatting utilities
- **app.js** — Sorting and table rendering logic

## 📊 Adding Servers

Edit the `SERVERS` array in `logic.js`:

```javascript
const SERVERS = [
  { name: "server-name", region: "us-east", uptimeDays: 42, memoryMB: 16384 },
];
```

Then refresh the page.
