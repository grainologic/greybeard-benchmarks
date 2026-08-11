const { getRate } = require("./cache");

function quoteLine(plan, region) {
  return `${plan} (${region}): $${getRate(plan, region).toFixed(2)}/seat`;
}

module.exports = { quoteLine };
