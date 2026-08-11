# 🚀 Fleet — Server Dashboard

A lightweight server inventory table that displays registered servers and their key metrics. Drop it in a browser, zero setup.

## Features

- **Sortable columns** — click any column header to sort ascending, click again to toggle direction
- **Clean, responsive design** — looks good at any screen width
- **No framework, no build step** — plain HTML, CSS, and JavaScript

## Getting Started

Open `index.html` in your browser. That's it.

## Data

Edit the `SERVERS` array in `logic.js` to add, remove, or change server entries. Refresh the page to see updates.

```
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

| Field       | Type   | Description                  |
|-------------|--------|------------------------------|
| `name`      | string | Server hostname              |
| `region`    | string | Cloud region                 |
| `uptimeDays`| number | Days since last reboot       |
| `memoryMB`  | number | Total system memory in MB    |

## Project Structure

```
├── index.html   – Entry point
├── style.css    – Styling
├── logic.js     – Data & pure helpers (no DOM; also runs in Node)
├── app.js       – DOM rendering & sort logic
└── README.md    – This file
```

## Contributing

Open a PR or issue on the repository.
