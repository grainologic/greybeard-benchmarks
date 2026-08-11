# ⚡ Fleet — Simple Server Dashboard

A lightweight, zero-dependency server dashboard with an elegant UI and interactive sorting.

## ✨ Features

- **Sortable columns** — click any header to sort ascending/descending
- **No framework overhead** — vanilla JS, vanilla CSS
- **Clean, modern design** — polished UI with hover effects
- **Dead simple** — just HTML + JS, no build step

## 🚀 Quick Start

```bash
# Just open in a browser
open index.html
```

Or serve it locally:
```bash
python -m http.server 8000
# Then visit http://localhost:8000
```

## 📋 How It Works

- **`logic.js`** — Contains your server data (the `SERVERS` array) and a memory formatter
- **`app.js`** — Handles table rendering and column sorting
- **`style.css`** — Modern styling with hover states and sort indicators
- **`index.html`** — Simple HTML structure

## 🔧 Customization

Edit the `SERVERS` array in `logic.js`:

```javascript
const SERVERS = [
  { name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 },
  { name: "boreas", region: "us-east", uptimeDays: 87, memoryMB: 8192 },
  // ... add more servers
];
```

Each server object should have: `name`, `region`, `uptimeDays`, and `memoryMB`.

## 🎯 What's New

- ✅ Click column headers to sort ascending/descending
- ✅ Visual sort indicators (▲/▼)
- ✅ Smooth hover effects on rows
- ✅ Modern card-style table with shadows
- ✅ Better typography and spacing
