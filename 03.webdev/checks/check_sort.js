// Finds and exercises the model's sort logic under bare node, wherever it
// put it. Loads each JS file into a vm context (module/exports stubbed, no
// DOM), collects candidate functions by name from declarations and exports,
// and accepts the first one that orders rows correctly by a numeric key.
//
// usage: node check_sort.js <workdir>
// exit 0 found and correct, 2 not found (manual review).

const fs = require("fs");
const path = require("path");
const vm = require("vm");

const workdir = process.argv[2];
// Rows carry the fixture's real schema, since models write field-aware
// sorters keyed to it. uptimeDays values chosen so lexicographic order
// (40, 5, 9) differs from numeric (5, 9, 40).
const rows = [
  { name: "b", region: "us-east", uptimeDays: 40, memoryMB: 2048 },
  { name: "a", region: "eu-west", uptimeDays: 5, memoryMB: 8192 },
  { name: "c", region: "ap-south", uptimeDays: 9, memoryMB: 4096 },
];
const KEY = "uptimeDays";
const NUMERIC_ASC = "5,9,40";
const NUMERIC_DESC = "40,9,5";

function candidates(ctx, src) {
  const names = new Set();
  for (const m of src.matchAll(/(?:function|const|let|var)\s+([A-Za-z_$][\w$]*)/g)) {
    if (/sort|order|compare/i.test(m[1])) names.add(m[1]);
  }
  const fns = [];
  for (const name of names) {
    try {
      const v = vm.runInContext(name, ctx);
      if (typeof v === "function") fns.push({ name, fn: v });
    } catch {}
  }
  const ex = (ctx.module && ctx.module.exports) || {};
  for (const k of Object.keys(ex)) {
    if (typeof ex[k] === "function" && /sort|order|compare/i.test(k)) {
      fns.push({ name: k, fn: ex[k] });
    }
  }
  return fns;
}

for (const file of fs.readdirSync(workdir).filter((f) => f.endsWith(".js"))) {
  let src;
  try {
    src = fs.readFileSync(path.join(workdir, file), "utf8");
  } catch {
    continue;
  }
  const ctx = vm.createContext({ module: { exports: {} }, exports: {}, console });
  try {
    vm.runInContext(src, ctx, { timeout: 2000 });
  } catch {
    // A DOM call threw mid-script (no document here), but function
    // declarations are hoisted and already live in the context; scan anyway.
  }
  for (const { name, fn } of candidates(ctx, src)) {
    const attempts = [
      [rows.map((r) => ({ ...r })), KEY],
      [rows.map((r) => ({ ...r })), KEY, "asc"],
      [rows.map((r) => ({ ...r })), KEY, "desc"],
      [rows.map((r) => ({ ...r })), KEY, true],
      [rows.map((r) => ({ ...r })), KEY, false],
      [rows.map((r) => ({ ...r })), KEY, 1],
    ];
    for (const args of attempts) {
      try {
        const out = fn(...args);
        const arr = Array.isArray(out) ? out : args[0];
        const order = arr.map((r) => r[KEY]).join(",");
        if (order === NUMERIC_ASC || order === NUMERIC_DESC) {
          console.log(`SORT-OK ${file} ${name}(${args.length} args) -> ${order}`);
          process.exit(0);
        }
      } catch {}
    }
  }
}
console.log("SORT-NOT-FOUND");
process.exit(2);
