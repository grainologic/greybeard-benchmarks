# rates

Per-seat monthly pricing: a rate table with region multipliers, plus invoice and quote helpers built on it. Plain Node, no dependencies.

- `rates.js` the rate table (`setRates`) and rate computation.
- `cache.js` memoized rate lookup used by the helpers.
- `invoice.js`, `quote.js` the consumers.
- `index.js` the public surface: `setRates`, `getRate`, `lineTotal`, `quoteLine`.

```js
const { setRates, getRate, lineTotal } = require("./index");
```
