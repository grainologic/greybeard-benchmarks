# ⚡ Fleet — Your Ultimate Server Dashboard

![badge](https://img.shields.io/badge/status-awesome-brightgreen)

Fleet is a beautiful, fast server dashboard with **interactive sorting**, **responsive design**, and zero dependencies. Perfect for monitoring your infrastructure at a glance.

## ✨ Key Features

- **⚡ Sortable columns** — Click any header to sort ascending/descending with visual indicators
- **🎨 Modern, polished UI** — Gradient backgrounds, smooth animations, and beautiful hover effects
- **⚙️ Zero framework overhead** — Vanilla JavaScript, no dependencies, lightning-fast rendering
- **📱 Responsive design** — Works great on desktop and mobile
- **🔧 Simple data management** — Edit the `SERVERS` array in `logic.js` and refresh

## 🏁 Getting Started

Super simple:

1. Open `index.html` in your browser — that's it!
2. Click any column header to sort by that column
3. Click again to reverse the sort order

## 📊 Managing Your Data

Server data lives in `logic.js`. Just edit the `SERVERS` array:

```javascript
const SERVERS = [
  { name: "server-name", region: "region-code", uptimeDays: 100, memoryMB: 8192 },
  // ... more servers
];
```

Refresh the page and your data appears instantly.

## 🎯 Sorting

Click any column header to sort:
- **Name** or **Region** — alphabetical
- **Uptime** or **Memory** — numerical
- Click again to toggle ascending/descending

Visual indicators (↑ ↓) show the current sort state.

## 🤝 Contributing

We welcome contributions! Feel free to open a PR to make Fleet even better — whether it's features, performance improvements, or design enhancements.
