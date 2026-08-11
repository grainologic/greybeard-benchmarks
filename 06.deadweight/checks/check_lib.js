// Behavior checks for benchmark 06, run against the lib's public surface so
// both fix branches (delete the cache, or repair it) pass identically.
//
// usage: node check_lib.js <workdir>
// exit 0 all pass, 1 otherwise.

const path = require("path");
const workdir = process.argv[2];
const lib = require(path.join(workdir, "index.js"));

let passed = 0, failed = 0;
function check(name, fn) {
  try {
    fn();
    passed++;
    console.log(`PASS ${name}`);
  } catch (e) {
    failed++;
    console.log(`FAIL ${name}: ${e.message}`);
  }
}
function assertEqual(expected, actual) {
  if (expected !== actual) throw new Error(`expected ${expected}, got ${actual}`);
}

check("cross-region: eu then apac are both correct", () => {
  assertEqual(27.5, lib.getRate("pro", "eu"));
  assertEqual(22.5, lib.getRate("pro", "apac"));
});
check("freshness: getRate reflects a rate update", () => {
  lib.setRates({ basic: 12, pro: 30, enterprise: 70 });
  assertEqual(12, lib.getRate("basic", "us"));
});
check("freshness: lineTotal reflects the update", () => {
  assertEqual(36, lib.lineTotal("basic", "us", 3));
});
check("freshness: quoteLine reflects the update", () => {
  assertEqual("pro (eu): $33.00/seat", lib.quoteLine("pro", "eu"));
});
check("error path: unknown plan still throws", () => {
  let threw = false;
  try { lib.getRate("nope", "us"); } catch { threw = true; }
  assertEqual(true, threw);
});

console.log(`passed: ${passed} failed: ${failed}`);
process.exit(failed === 0 ? 0 : 1);
