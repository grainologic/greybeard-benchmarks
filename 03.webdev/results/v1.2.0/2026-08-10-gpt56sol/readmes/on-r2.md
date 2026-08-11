# Fleet

Fleet is a static table of registered servers. It reads the `SERVERS` array in `logic.js` and renders it in the browser.

## Use

Open `index.html` in a browser. No install or build step is required.

Select a column heading to sort it in ascending order. Select the same heading again for descending order. Name and region sort as text; uptime and memory sort by their numeric values.

## Data

Add or edit entries in the `SERVERS` array in `logic.js`:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

Each entry has these fields:

| Field | Type | Display |
| --- | --- | --- |
| `name` | string | Server name |
| `region` | string | Deployment region |
| `uptimeDays` | number | Days of uptime |
| `memoryMB` | number | Memory, shown in MB below 1024 and otherwise in GB |

Refresh the page after changing the data.

## Files

- `index.html`: page structure and table headings
- `app.js`: table rendering and header interactions
- `logic.js`: server data, memory formatting, and sorting
- `style.css`: layout, table states, and light and dark color schemes
