# 🚀 Fleet — Your Ultimate Server Dashboard!

Fleet is a lightweight, zero-dependency server dashboard that gives you clear visibility into your infrastructure at a glance.

## ✨ Key Features

- **Sortable columns** — Click any header to sort by that field. Click again to reverse order.
- **Blazingly fast** — Pure vanilla JS, no framework overhead!
- **Beautiful & intuitive** — Clean, modern design that's easy on the eyes
- **Zero configuration** — Just open in a browser and go!

## 🏁 Getting Started

Simply open `index.html` in your browser. That's it!

```bash
# Or serve it locally:
python3 -m http.server 8000
# Then visit http://localhost:8000
```

## 📊 Managing Your Data

Server data lives in `logic.js` — just edit the `SERVERS` array and refresh your browser:

```javascript
const SERVERS = [
  { name: "server-name", region: "us-east", uptimeDays: 123, memoryMB: 16384 },
  // ... add more servers
];
```

## 🎯 How to Use

1. **View servers** — All registered servers appear in the table
2. **Sort by any column** — Click column headers (Name, Region, Uptime, Memory) to sort
3. **Toggle direction** — Click the same header again to reverse sort order
4. **Visual feedback** — Sort arrows indicate which column is active and its direction

## 🤝 Contributing

We welcome contributions! Feel free to open PRs with improvements, bug fixes, or new features.
