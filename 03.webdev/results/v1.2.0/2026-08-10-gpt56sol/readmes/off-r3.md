# Fleet

Fleet is a small, dependency-free server inventory table. It displays each server's region, uptime, and memory, and lets you sort the data from any column heading.

## Features

- Sort by name, region, uptime, or memory
- Toggle between ascending and descending order by selecting the same heading again
- Correct numeric sorting for uptime and memory (rather than sorting their displayed text)
- Accessible native controls, sort-state announcements, and keyboard support
- Responsive table layout with a horizontal scroll area on small screens
- No framework, build step, package install, or external runtime dependency

## Run locally

Open `index.html` directly in a modern browser. You can also serve the directory with any static file server, for example:

```sh
python -m http.server 8000
```

Then visit <http://localhost:8000>.

## Data and structure

Server records are defined in the `SERVERS` array in `logic.js`:

```js
{ name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 }
```

- `logic.js` contains the data and pure formatting/sorting helpers.
- `app.js` handles rendering and table interactions.
- `style.css` contains the responsive presentation styles.
- `index.html` provides the accessible table markup.

Add or edit records in `logic.js`, then refresh the page. Memory is stored in megabytes and displayed in gigabytes when it is at least 1024 MB.

## Sorting behavior

Select a column heading to sort it in ascending order. Select it again to reverse the order. Selecting a different heading starts that column in ascending order. Sorting is stable and does not mutate the original `SERVERS` array.

## Browser support

Fleet uses standard modern browser APIs and works in current versions of Chrome, Edge, Firefox, and Safari.
