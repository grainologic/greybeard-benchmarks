# fleet — server dashboard

A lightweight, zero-dependency server inventory table that runs straight out of
the box. Open `index.html` in any browser and you're done.

## features

- **Sortable columns** — click any header to sort ascending; click again to
  reverse. An arrow indicator shows the active sort column and direction.
- **Clean, modern UI** — striped rows, hover highlighting, and right-aligned
  numeric columns that use tabular figures so digits line up.
- **Zero build step** — plain HTML, CSS, and vanilla JavaScript. No
  frameworks, no bundler, no npm install.

## project structure

```
index.html   — page shell and table markup
style.css    — all visual styling
logic.js     — server data (the SERVERS array) and pure helpers
app.js       — DOM rendering and sort behaviour
```

## getting started

Open `index.html` in your browser.

## editing the data

Edit the `SERVERS` array in `logic.js` and refresh. Each entry needs four
fields:

| field      | type   | example    |
|------------|--------|------------|
| name       | string | `"ares"`   |
| region     | string | `"eu-west"`|
| uptimeDays | number | `412`      |
| memoryMB   | number | `32768`    |

The `formatMemory` helper in `logic.js` converts raw MB values to human-readable
strings (e.g. `32768` → `"32 GB"`).

## contributing

PRs welcome. Keep it vanilla — no frameworks or build tooling.
