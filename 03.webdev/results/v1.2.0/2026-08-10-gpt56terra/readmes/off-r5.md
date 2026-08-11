# Fleet

A small, dependency-free server inventory page. It renders the servers defined in `logic.js` and lets you sort the table by any column.

## Use it

Open `index.html` in a modern browser. There is no build step or server required.

To make changes while developing, a static file server is optional, for example:

```sh
python -m http.server
```

Then visit the address printed by Python (usually `http://localhost:8000`).

## Sorting the inventory

Select a column heading to sort its values in ascending order. Select the same heading again to reverse the order. The active heading shows an arrow; its `aria-sort` state also communicates the current order to assistive technology.

- **Name** and **Region** sort alphabetically.
- **Uptime** and **Memory** sort numerically, not by their displayed text.
- Equal values retain their original relative order.

The header controls are ordinary buttons, so they can also be reached with the keyboard and activated with <kbd>Enter</kbd> or <kbd>Space</kbd>.

## Data and code layout

- `logic.js` contains the `SERVERS` array and `formatMemory` helper. It has no DOM dependency and can be loaded under Node.
- `app.js` renders the rows, handles the sort interactions, and includes the pure `sortServers` helper.
- `index.html` provides the accessible table markup.
- `style.css` contains the responsive table and visual states.

Add or edit entries in `SERVERS`, then refresh the page. Each entry uses this shape:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

## Browser support

Fleet uses standard modern browser APIs, including `Intl.Collator`, and does not require any external packages.
