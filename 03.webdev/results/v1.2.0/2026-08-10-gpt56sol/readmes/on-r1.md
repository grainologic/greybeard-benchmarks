# Fleet

A static table of registered servers. Click a column heading to sort it in ascending or descending order.

## Run

Open `index.html` in a browser. Fleet has no build step or dependencies.

## Update the data

Edit the `SERVERS` array in `logic.js`, then refresh the page. Each server has these fields:

- `name`
- `region`
- `uptimeDays`
- `memoryMB`

Memory is stored in megabytes and displayed in gigabytes when it is at least 1024 MB.

## Check the JavaScript

Run this command with Node.js:

```sh
node --check logic.js && node --check app.js
```
