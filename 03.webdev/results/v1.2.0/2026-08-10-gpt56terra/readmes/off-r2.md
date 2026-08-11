# Fleet

A small, dependency-free server inventory page. It displays the servers defined in `logic.js` and lets you sort the table by any column.

## Run it

There is no build step or server required. Open `index.html` in a modern browser:

```text
index.html
```

For local development, serving the folder with any static-file server is also fine.

## Using the table

- Select a column heading to sort by that value.
- Select the same heading again to switch between ascending and descending order.
- The active direction is shown with an arrow; the headers are keyboard-accessible and expose their sort state to assistive technology.
- On narrow screens, the table can be scrolled horizontally without clipping columns.

## Data and project layout

| File | Purpose |
| --- | --- |
| `index.html` | Page structure and table container. |
| `logic.js` | The `SERVERS` data set and the `formatMemory` helper. It has no DOM dependencies and can be required from Node. |
| `app.js` | Table rendering, accessible sortable headers, and client-side sorting state. |
| `style.css` | Responsive dashboard and table styling. |

### Updating the inventory

Edit the `SERVERS` array in `logic.js`. Each server needs these fields:

```js
{
  name: "ares",
  region: "eu-west",
  uptimeDays: 412,
  memoryMB: 32768
}
```

Refresh the page after saving. Memory is stored in megabytes and is displayed as MB or rounded GB.

## Browser support

Fleet uses standard modern browser APIs and does not require external libraries or a framework.
