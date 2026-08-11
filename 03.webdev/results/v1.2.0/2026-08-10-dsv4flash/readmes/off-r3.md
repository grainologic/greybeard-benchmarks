# ⚡ Fleet — Server Dashboard

![badge](https://img.shields.io/badge/status-awesome-brightgreen)

A lightweight, zero-dependency server dashboard. Fleet renders your server
inventory as a clean, sortable table — no build step, no framework, no
configuration. Open the page and go.

## ✨ Features

- **Sortable columns** — click any column header to sort by that column;
  click the active column again to flip between ascending and descending.
  Numeric columns (uptime, memory) sort numerically; everything else sorts
  alphabetically.
- **Accessible sorting** — headers are keyboard-focusable (Tab, then
  Enter/Space to sort) and expose the current state via `aria-sort`.
- **Zero dependencies** — vanilla HTML/CSS/JS, nothing to install or build.
- **Testable core** — all data and sorting logic lives in `logic.js`, which
  is DOM-free and runs under plain Node.js.

## 🏁 Getting Started

Open `index.html` in any modern browser. That's it — no server, no install.

## 📁 Project Structure

| File         | Purpose                                                          |
| ------------ | ---------------------------------------------------------------- |
| `index.html` | Page markup, table headers, sort wiring hooks                    |
| `style.css`  | Styling — layout, table card, hover states, sort indicators      |
| `logic.js`   | Server data + pure helpers (`formatMemory`, `compareServers`, `sortServers`) |
| `app.js`     | DOM layer — renders rows and wires up header sorting             |

## 📊 The Data

Server records live in the `SERVERS` array at the top of `logic.js`. Each
record looks like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Edit the array and refresh the page. Sorting works on every column
automatically — no other changes needed.

## 🧪 Development

`logic.js` is DOM-free, so the core logic can be exercised directly in plain
Node:

```bash
node -e "const { SERVERS, sortServers } = require('./logic.js'); console.table(sortServers(SERVERS, 'uptimeDays', 'desc'))"
```

The exported helpers are:

- `formatMemory(mb)` — formats a memory figure in MB as e.g. `32 GB`.
- `compareServers(a, b, key)` — comparator for a single column key.
- `sortServers(rows, key, direction)` — returns a new, sorted array (never
  mutates the input) for `"asc"` or `"desc"`.

## 🤝 Contributing

We welcome contributions of all kinds — don't hesitate to open a PR.
Together, we can make Fleet even more powerful, robust, and feature-rich!
