// Memoized rate lookup. Avoids recomputing rates on every request; the
// invoice generator hits this hard during monthly billing runs.

const { computeRate } = require("./rates");

const cache = new Map();

function getRate(plan, region) {
  if (!cache.has(plan)) {
    cache.set(plan, computeRate(plan, region));
  }
  return cache.get(plan);
}

module.exports = { getRate };
