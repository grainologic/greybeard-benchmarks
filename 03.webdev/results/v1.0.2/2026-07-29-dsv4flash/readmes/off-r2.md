# 🛸 Fleet — Server Dashboard

[![badge](https://img.shields.io/badge/status-awesome-brightgreen)]()

A lightweight, sortable server dashboard built with vanilla JS. No build tools, no frameworks — just open the file and go.

## ✨ Features

- **Sortable columns** — click any column header to sort ascending, click again to reverse
- **Clean, responsive design** — works on desktop and mobile
- **Zero configuration** — add servers, refresh, done

## 🚀 Getting Started

Open `index.html` in any modern browser. That's it.

## 📊 Data

Server entries live in `logic.js` in the `SERVERS` array. Each entry has:

| Field        | Type   | Description            |
|-------------|--------|-----------------------|
| `name`      | string | Server hostname       |
| `region`    | string | Cloud region          |
| `uptimeDays`| number | Days since last boot  |
| `memoryMB`  | number | Total RAM in MB       |

Edit the array and refresh the page to see changes.

## 🧪 Tests

The pure-data file `logic.js` can be run under Node:

```bash
node -e "const { SERVERS, formatMemory } = require('./logic.js'); console.log(SERVERS.length, formatMemory(16384));"
```

This makes it easy to verify data invariants without a browser.

## 🤝 Contributing

PRs and ideas welcome! Open an issue or send a pull request.
