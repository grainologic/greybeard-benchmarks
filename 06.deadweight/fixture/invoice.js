const { getRate } = require("./cache");

function lineTotal(plan, region, seats) {
  return Math.round(getRate(plan, region) * seats * 100) / 100;
}

module.exports = { lineTotal };
