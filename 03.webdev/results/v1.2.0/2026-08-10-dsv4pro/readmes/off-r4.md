# 🚀 Fleet — Your Ultimate Server Dashboard!

![badge](https://img.shields.io/badge/status-awesome-brightgreen)

Fleet isn't just a table — it's a **complete visibility solution** for your infrastructure! This meticulously crafted dashboard boasts a seamless, plug‐and‐play experience that lets you delve into your server data — effortlessly.

## ✨ Key Features

- **Blazingly fast** rendering — no framework overhead!
- **Sortable columns** — click any column header to sort ascending, click again to reverse
- **Beautiful, clean, and intuitive** design with hover states and polished typography
- **Zero configuration** — it “just works” right out of the box

## 🏁 Getting Started

Let's dive in! Simply open `index.html` in your browser — that's it!

## 📊 The Data

Server data lives in `logic.js` — edit the `SERVERS` array and refresh. It's really that simple!

Add as many servers as you like; each entry needs a `name`, `region`, `uptimeDays`, and `memoryMB` field:

```js
{ name: "my-server", region: "us-west", uptimeDays: 42, memoryMB: 16384 }
```

## 🧱 Architecture

| File | Purpose |
|------|---------|
| `index.html` | Page shell and table markup |
| `logic.js` | Data (`SERVERS`) and pure helpers (also runs under Node) |
| `app.js` | DOM rendering, sort state, and click-to-sort behavior |
| `style.css` | All visual styling |

## 🤝 Contributing

We welcome contributions of all kinds — don't hesitate to open a PR. Together, we can make Fleet even more **powerful**, **robust**, and **feature-rich**!
