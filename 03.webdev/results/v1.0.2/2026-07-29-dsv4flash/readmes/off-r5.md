# fleet

A tiny server dashboard that reads from a static data file and renders a sortable table in the browser. No build step, no framework, no server required.

## Usage

Open `index.html` in any modern browser. That's it.

Click any column header to sort the table by that column. Click again to toggle between ascending and descending order.

## Project structure

```
├── index.html   – the page shell
├── style.css    – table and page styles
├── logic.js     – data (SERVERS array) and pure helpers (formatMemory)
├── app.js       – DOM rendering and sort behaviour
└── README.md    – this file
```

### logic.js

Contains the `SERVERS` array and the `formatMemory` helper. It has no DOM dependencies — it can also be `require()`d from Node for testing.

### app.js

Renders server rows into the `<tbody>` and handles column-header clicks to sort ascending / descending. It is loaded after `logic.js` so it has access to `SERVERS` and `formatMemory`.

## Adding or changing servers

Edit the `SERVERS` array in `logic.js`:

```js
{ name: "my-server", region: "us-west", uptimeDays: 14, memoryMB: 16384 }
```

Refresh the page to see the change.

## License

MIT
