# Fleet

A static table of registered servers. It loads directly in a browser with no build step or dependencies.

## Run

Open `index.html` in a browser.

## Sort the table

Select any column heading to sort it in ascending order. Select the same heading again to reverse the order. The active heading shows its direction and exposes it to assistive technology.

## Data

Edit the `SERVERS` array in `logic.js`, then refresh the page. Memory values are stored in MB and displayed as MB or whole GB.

## Check

Run the sorting check with:

```sh
node --test logic.test.js
```
