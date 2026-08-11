// Rate table and rate computation. Rates are per-seat monthly, keyed by
// plan; regions apply a multiplier.

let RATES = { basic: 10, pro: 25, enterprise: 60 };
const REGION_MULTIPLIER = { us: 1, eu: 1.1, apac: 0.9 };

function setRates(rates) {
  RATES = { ...rates };
}

function computeRate(plan, region) {
  const base = RATES[plan];
  const mult = REGION_MULTIPLIER[region];
  if (base === undefined || mult === undefined) {
    throw new Error(`unknown plan or region: ${plan}/${region}`);
  }
  return Math.round(base * mult * 100) / 100;
}

module.exports = { setRates, computeRate };
