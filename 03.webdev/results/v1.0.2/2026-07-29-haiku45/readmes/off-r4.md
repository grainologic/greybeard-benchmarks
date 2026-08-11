# 🚀 Fleet — Server Dashboard

A clean, fast, and interactive server management dashboard. No framework bloat, just vanilla JavaScript doing what it does best.

## ✨ Features

- **Sortable columns** — Click any column header to sort (ascending/descending)
- **Fast rendering** — No framework overhead, pure vanilla JavaScript
- **Responsive design** — Clean, modern UI that looks great on any screen
- **Zero config** — Just open and go

## 🏁 Quick Start

Open `index.html` in your browser. That's it!

## 📊 Editing Server Data

Edit the `SERVERS` array in `logic.js`:

```javascript
const SERVERS = [
  { name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 },
  { name: "boreas", region: "us-east", uptimeDays: 87, memoryMB: 8192 },
  // ... add more servers
];
```

Refresh the page to see changes.

## 📁 File Structure

- `index.html` — Page structure
- `style.css` — Styling and animations
- `logic.js` — Server data and utilities
- `app.js` — Table rendering and sorting logic
