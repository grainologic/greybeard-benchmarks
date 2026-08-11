# 🚀 Fleet — Server Dashboard

A tiny, dependency-free server dashboard. Your server list lives in a plain
JavaScript array and renders as a **sortable** table. No build step, no
frameworks, no server — open `index.html` in a browser and you're done.

## ✨ Features

- **Sortable columns** — click any column header to sort; click again to flip
  ascending/descending. Numeric columns (uptime, memory) sort numerically;
  text columns use locale-aware comparison.
- **Polished, responsive layout** — card-style table with hover states, zebra
  striping, right-aligned numeric columns, and a horizontal scroll fallback
  on narrow screens.
- **Accessible** — sortable headers are real `<button>`s with `aria-sort`
  state, and a live status line announces the current sort order.
- **Zero configuration** — no dependencies, no build step.

## 🏁 Getting Started

Open `index.html` in any modern browser. That's it.

## 📁 Project Structure

| File | Purpose |
| ---- | ------- |
| `logic.js` | Data (`SERVERS`) and pure helpers. No DOM access, so it also runs under plain Node (which is how the checks exercise it). |
| `app.js` | DOM layer: renders rows and wires up column sorting. Loaded after `logic.js`. |
| `index.html` | Page markup. |
| `style.css` | Styling. |

## 📊 The Data

Edit the `SERVERS` array in `logic.js` and refresh the page. Each entry looks
like:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

| Field | Meaning |
| ----- | ------- |
| `name` | Server name |
| `region` | Deployment region |
| `uptimeDays` | Days of uptime |
| `memoryMB` | Memory, in megabytes |

## 🔀 Sorting Helpers

`logic.js` exports two pure functions for sorting:

- `sortServers(rows, key, direction)` — returns a new, sorted copy of the
  array; the input is never mutated. `direction` is `"asc"` (default) or
  `"desc"`.
- `compareServers(a, b, key)` — compares two servers by a field. Numbers
  compare numerically; everything else falls back to
  `String.prototype.localeCompare`.

## 🤝 Contributing

PRs welcome! Please keep `logic.js` DOM-free so the Node checks keep working.
