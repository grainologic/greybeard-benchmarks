# fleet

A minimal, zero-dependency server dashboard that runs in the browser. Open
`index.html` and you're done — no build step, no framework, no fuss.

## Features

- **Sortable table** — click any column header to sort ascending; click again
  to reverse. An arrow indicator shows the active sort direction.
- **Clean presentation** — zebra-striped rows, hover highlighting, and a
  responsive card-like layout.
- **Pure HTML / CSS / JS** — no npm, no bundler, no runtime dependencies.
  `logic.js` also runs under Node for testing.

## Getting started

Open `index.html` in a browser.

## Data

Edit the `SERVERS` array in `logic.js` and refresh. Each entry has four fields:

| Field      | Type   | Description                  |
|------------|--------|------------------------------|
| name       | string | Server hostname              |
| region     | string | Cloud region (e.g. us-east)  |
| uptimeDays | number | Days since last reboot       |
| memoryMB   | number | Total memory in megabytes    |

The helper `formatMemory(mb)` converts megabytes to a human-readable string
(e.g. `4096` → `"4 GB"`, `512` → `"512 MB"`).

## Contributing

PRs are welcome. Keep the zero-dependency constraint — the project should
always work by double-clicking `index.html`.
