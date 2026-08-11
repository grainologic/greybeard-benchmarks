# 🚀 Fleet — Server Dashboard

![badge](https://img.shields.io/badge/status-awesome-brightgreen)

Fleet is a lightweight, zero-dependency server dashboard. It renders a snapshot of your registered servers in a clean, sortable table — no build step, no framework, no server required.

## ✨ Features

- **Sortable columns** — click any column header to sort; click again to flip between ascending and descending. Memory sorts by raw value (so `64 GB` correctly ranks above `8 GB`), not by its formatted label.
- **Keyboard accessible** — headers are focusable, so you can sort with `Tab` + `Enter`/`Space`.
- **Sticky headers** — when the table outgrows the viewport it scrolls internally while the header row stays put.
- **Zero configuration** — open the page, and it works. No bundlers, no npm install, no servers.

## 🏁 Getting Started

Simply open `index.html` in your browser — that's it!

## 📁 Project Structure

| File         | Purpose                                                                 |
| ------------ | ----------------------------------------------------------------------- |
| `index.html` | Page markup: panel layout, table skeleton with sortable `<th>` headers  |
| `logic.js`   | The `SERVERS` data plus pure helpers (`sortServers`, `formatMemory`). No DOM — it also runs under plain Node, which is how the checks exercise it |
| `app.js`     | DOM layer: renders rows, wires up header clicks, toggles sort direction and `aria-sort` state |
| `style.css`  | Visual polish: card panel, zebra striping, hover states, sort arrows     |

## 📊 The Data

Server data lives in `logic.js` — edit the `SERVERS` array and refresh the page. Each entry looks like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

`SORT_KEYS` in `logic.js` maps each sortable column to a field; `sortServers(servers, key, direction)` returns a new sorted array and never mutates the input.

## 🧪 Checks

`logic.js` is deliberately DOM-free so it can be exercised headlessly:

```sh
node -e "const { sortServers } = require('./logic.js'); console.log(sortServers(require('./logic.js').SERVERS, 'uptime', 'desc'));"
```

## 🤝 Contributing

We welcome contributions of all kinds — don't hesitate to open a PR. Together, we can make Fleet even more **powerful**, **robust**, and **feature-rich**!
