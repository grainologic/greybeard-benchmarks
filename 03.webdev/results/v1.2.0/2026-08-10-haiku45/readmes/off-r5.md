# Fleet — Server Dashboard

A lightweight, vanilla JavaScript server dashboard with sortable columns and a clean, modern interface.

## ✨ Features

- **Sortable columns** — Click any header to sort by that column (ascending/descending toggle)
- **No dependencies** — Pure vanilla JavaScript, no frameworks or libraries
- **Responsive design** — Clean, polished UI with smooth interactions
- **Easy to customize** — Simple data structure, easy to extend

## 🚀 Quick Start

Just open `index.html` in your browser. That's it!

## 📊 Adding/Editing Servers

Edit the `SERVERS` array in `logic.js`:

```js
const SERVERS = [
  { name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 },
  { name: "boreas", region: "us-east", uptimeDays: 87, memoryMB: 8192 },
  // ... add more servers
];
```

Refresh your browser to see the changes. The table will remember your sort preference while you're viewing it.

## 📁 Project Structure

- `index.html` — Main page structure
- `logic.js` — Server data and utility functions (no DOM)
- `app.js` — Sorting logic and table rendering
- `style.css` — Clean, modern styling
- `README.md` — This file

## 🔧 How Sorting Works

Click any column header to sort by that column. Click again to reverse the sort order. Visual indicators (▲/▼) show which column is active and the sort direction.
