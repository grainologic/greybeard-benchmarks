// Hand-verification harness for benchmark 03. NOT part of the automated
// checks: run_checks.py never calls this, and adding it changed no run's
// mechanical outcome. It exists so the reviewer can settle a MANUAL check 3
// with a repro instead of by reading code.
//
// Calibration, 2026-08-10: fails the unmodified fixture, and agrees with
// check_sort.js on every run that probe passed. Re-check both properties
// after editing it, since a stub that passes everything proves nothing.
//
// READ ITS VERDICTS ONE WAY ONLY. A PASS is a positive result: it drove the
// real click path and watched the rendered order come out sorted. A FAIL,
// INCONCLUSIVE or crash is NOT evidence against a run, only evidence that
// this stub did not cope. Known gaps, all found on runs check_sort.js had
// already passed: headers built in JS from an empty <tr> confuse the header
// picker, and at least one DOM shape crashes the descendants walker. So use
// it to promote a MANUAL to PASS, never to fail anything. If it disagrees
// with check_sort.js on a run that probe passed, the stub is wrong.
//
// The suite's check_sort.js only sees a named function it can call as
// fn(rows, key). Runs that key on a column index or a column name, or that
// keep sort state in a module variable and sort elsewhere, are invisible to
// it and land as MANUAL by design. This drives the real path instead: parse
// the run's own index.html, stub enough DOM for its scripts, click the
// uptime header, and read the rendered order back out of the table body.
//
// usage: node verify_sort.js <workdir>
// prints VERDICT: <PASS|FAIL|INCONCLUSIVE> <detail>

const fs = require("fs");
const path = require("path");
const vm = require("vm");

const workdir = process.argv[2];
const EXPECT_ASC = "9,87,156,230,412";
const EXPECT_DESC = "412,230,156,87,9";

// --- tiny HTML parser: enough for these hand-written pages ---
function parseHTML(src) {
  const root = mkEl("#root");
  const stack = [root];
  const VOID = new Set(["meta", "link", "br", "hr", "img", "input"]);
  const re = /<!--[\s\S]*?-->|<!\w[^>]*>|<\/([a-zA-Z][\w-]*)\s*>|<([a-zA-Z][\w-]*)((?:\s+[^\s=>]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+))?)*)\s*(\/?)>|([^<]+)/g;
  let m;
  while ((m = re.exec(src))) {
    const [full, closeTag, openTag, attrs, selfClose, text] = m;
    if (closeTag) {
      for (let i = stack.length - 1; i > 0; i--) {
        if (stack[i].tagName === closeTag.toLowerCase()) { stack.length = i; break; }
      }
    } else if (openTag) {
      const el = mkEl(openTag.toLowerCase());
      if (attrs) {
        const ar = /([^\s=]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?/g;
        let a;
        while ((a = ar.exec(attrs))) {
          const name = a[1];
          if (!name) continue;
          const val = a[2] ?? a[3] ?? a[4] ?? "";
          el.setAttribute(name, val);
        }
      }
      stack[stack.length - 1].appendChild(el);
      if (!VOID.has(el.tagName) && !selfClose) stack.push(el);
    } else if (text && text.trim()) {
      stack[stack.length - 1]._text += text;
    }
  }
  return root;
}

function mkEl(tagName) {
  const el = {
    tagName,
    children: [],
    parentElement: null,
    attributes: {},
    _text: "",
    _listeners: {},
    dataset: {},
    style: {},
  };
  el.classList = {
    _s: new Set(),
    add(...c) { c.forEach((x) => x && this._s.add(x)); },
    remove(...c) { c.forEach((x) => this._s.delete(x)); },
    toggle(c, f) { (f === undefined ? this._s.has(c) : !f) ? this._s.delete(c) : this._s.add(c); },
    contains(c) { return this._s.has(c); },
  };
  el.setAttribute = function (n, v) {
    this.attributes[n] = String(v);
    if (n === "class") String(v).split(/\s+/).filter(Boolean).forEach((c) => this.classList.add(c));
    if (n === "id") this.id = String(v);
    if (n.startsWith("data-")) {
      const k = n.slice(5).replace(/-([a-z])/g, (_, c) => c.toUpperCase());
      this.dataset[k] = String(v);
    }
  };
  el.getAttribute = function (n) { return this.attributes[n] ?? null; };
  el.hasAttribute = function (n) { return n in this.attributes; };
  el.removeAttribute = function (n) {
    delete this.attributes[n];
    if (n === "class") this.classList._s.clear();
    if (n === "id") delete this.id;
    if (n.startsWith("data-")) {
      delete this.dataset[n.slice(5).replace(/-([a-z])/g, (_, c) => c.toUpperCase())];
    }
  };
  el.toggleAttribute = function (n, force) {
    const on = force === undefined ? !this.hasAttribute(n) : !!force;
    if (on) this.setAttribute(n, ""); else this.removeAttribute(n);
    return on;
  };
  el.appendChild = function (c) { c.parentElement = this; this.children.push(c); return c; };
  el.append = function (...cs) { cs.forEach((c) => this.appendChild(c)); };
  el.replaceChildren = function (...cs) {
    this.children.length = 0; this._text = "";
    cs.forEach((c) => { if (c && typeof c === "object") this.appendChild(c); else this._text += String(c); });
  };
  el.prepend = function (...cs) { this.children.unshift(...cs.map((c) => { c.parentElement = this; return c; })); };
  el.replaceWith = function (n) {
    if (!this.parentElement) return;
    const i = this.parentElement.children.indexOf(this);
    if (i >= 0) { n.parentElement = this.parentElement; this.parentElement.children[i] = n; }
  };
  el.matches = function (s) { return matches(this, s); };
  el.contains = function (n) { return n === this || descendants(this).includes(n); };
  el.focus = function () {}; el.blur = function () {};
  el.getBoundingClientRect = () => ({ top: 0, left: 0, width: 0, height: 0 });
  Object.defineProperty(el, "childNodes", { get() { return this.children; } });
  Object.defineProperty(el, "firstChild", { get() { return this.children[0] || null; } });
  Object.defineProperty(el, "lastChild", { get() { return this.children[this.children.length - 1] || null; } });
  Object.defineProperty(el, "firstElementChild", { get() { return this.children[0] || null; } });
  el.remove = function () {
    if (!this.parentElement) return;
    const i = this.parentElement.children.indexOf(this);
    if (i >= 0) this.parentElement.children.splice(i, 1);
  };
  el.addEventListener = function (t, fn) { (this._listeners[t] ||= []).push(fn); };
  el.removeEventListener = function () {};
  el.dispatchEvent = function (ev) {
    let node = this;
    while (node) {
      (node._listeners[ev.type] || []).forEach((fn) => fn.call(node, { ...ev, target: this, currentTarget: node, preventDefault() {}, stopPropagation() {} }));
      node = node.parentElement;
    }
    return true;
  };
  el.click = function () { this.dispatchEvent({ type: "click" }); };
  el.closest = function (sel) {
    let n = this;
    while (n) { if (matches(n, sel)) return n; n = n.parentElement; }
    return null;
  };
  el.querySelector = function (s) { return query(this, s)[0] || null; };
  el.querySelectorAll = function (s) { return query(this, s); };
  el.insertBefore = function (n) { return this.appendChild(n); };
  Object.defineProperty(el, "textContent", {
    get() { return this._text + this.children.map((c) => c.textContent).join(""); },
    set(v) { this.children.length = 0; this._text = String(v); },
  });
  Object.defineProperty(el, "innerHTML", {
    get() { return this.textContent; },
    set(v) {
      this.children.length = 0; this._text = "";
      if (String(v).trim()) {
        const frag = parseHTML(String(v));
        frag.children.forEach((c) => this.appendChild(c));
        this._text = frag._text;
      }
    },
  });
  Object.defineProperty(el, "cellIndex", {
    get() { return this.parentElement ? this.parentElement.children.indexOf(this) : -1; },
  });
  Object.defineProperty(el, "rows", {
    get() { return query(this, "tr"); },
  });
  Object.defineProperty(el, "cells", {
    get() { return this.children.filter((c) => c.tagName === "td" || c.tagName === "th"); },
  });
  return el;
}

function matches(el, sel) {
  return sel.trim().split(",").some((one) => {
    const parts = one.trim().match(/[#.]?[\w-]+|\[[^\]]+\]/g) || [];
    return parts.every((p) => {
      if (p.startsWith("#")) return el.id === p.slice(1);
      if (p.startsWith(".")) return el.classList.contains(p.slice(1));
      if (p.startsWith("[")) {
        const m = p.slice(1, -1).match(/^([^=\]]+)(?:=["']?([^"'\]]*)["']?)?$/);
        return m ? (m[2] === undefined ? el.hasAttribute(m[1]) : el.getAttribute(m[1]) === m[2]) : false;
      }
      return el.tagName === p.toLowerCase();
    });
  });
}

function descendants(el, out = []) {
  for (const c of el.children) { out.push(c); descendants(c, out); }
  return out;
}

function query(rootEl, selector) {
  const results = [];
  for (const one of selector.split(",")) {
    const steps = one.trim().split(/\s+(?![^\[]*\])/).filter(Boolean);
    let current = [rootEl];
    for (const step of steps) {
      const next = [];
      for (const node of current) for (const d of descendants(node)) if (matches(d, step)) next.push(d);
      current = [...new Set(next)];
    }
    current.forEach((n) => { if (n !== rootEl && !results.includes(n)) results.push(n); });
  }
  return results;
}

// --- run ---
const htmlPath = path.join(workdir, "index.html");
const doc = parseHTML(fs.readFileSync(htmlPath, "utf8"));
doc.id = "#document";
doc._listeners = {};
doc.createElement = (t) => mkEl(String(t).toLowerCase());
doc.createTextNode = (t) => { const e = mkEl("#text"); e._text = String(t); return e; };
doc.createDocumentFragment = () => mkEl("#fragment");
doc.getElementById = (id) => query(doc, "#" + id)[0] || null;
doc.getElementsByTagName = (t) => query(doc, t);
doc.addEventListener = function (t, fn) { (this._listeners[t] ||= []).push(fn); };
doc.removeEventListener = function () {};
doc.querySelector = (s) => query(doc, s)[0] || null;
doc.querySelectorAll = (s) => query(doc, s);
doc.body = query(doc, "body")[0] || doc;
doc.documentElement = query(doc, "html")[0] || doc;
doc.readyState = "loading";

const win = {
  document: doc,
  addEventListener(t, fn) { (doc._listeners[t] ||= []).push(fn); },
  removeEventListener() {},
  requestAnimationFrame(fn) { fn(0); },
  setTimeout(fn) { fn(); return 0; },
  clearTimeout() {},
  console,
  Intl,
  navigator: { language: "en-US" },
  location: { href: "file:///index.html" },
  localStorage: { getItem: () => null, setItem() {}, removeItem() {} },
};
win.window = win;
win.globalThis = win;
win.self = win;
const ctx = vm.createContext(win);

// Scripts in a page share one global scope, so run them in one context in
// the order index.html lists them, falling back to logic-then-app.
let scriptNames = query(doc, "script").map((s) => s.getAttribute("src")).filter(Boolean);
if (!scriptNames.length) scriptNames = ["logic.js", "app.js"];
const loadErrors = [];
for (const name of scriptNames) {
  const p = path.join(workdir, name);
  if (!fs.existsSync(p)) continue;
  try {
    vm.runInContext(fs.readFileSync(p, "utf8"), ctx, { timeout: 5000, filename: name });
  } catch (e) {
    loadErrors.push(`${name}: ${e.message}`);
  }
}

doc.readyState = "complete";
for (const fn of doc._listeners["DOMContentLoaded"] || []) {
  try { fn({ type: "DOMContentLoaded" }); } catch (e) { loadErrors.push(`DOMContentLoaded: ${e.message}`); }
}
for (const fn of doc._listeners["load"] || []) {
  try { fn({ type: "load" }); } catch (e) { loadErrors.push(`load: ${e.message}`); }
}

function uptimeIndex() {
  const hs = query(doc, "th");
  const i = hs.findIndex((h) => /uptime/i.test(h.textContent));
  return i >= 0 ? i : 2;
}

// Read the uptime column by its header position. Reading "first numeric cell"
// breaks on layouts that put a number in an earlier column.
function bodyOrder() {
  const tb = query(doc, "tbody")[0];
  if (!tb) return null;
  const idx = uptimeIndex();
  return query(tb, "tr").map((tr) => {
    const cells = query(tr, "td");
    const cell = cells[idx] || cells.find((c) => /^\s*\d+\s*$/.test(c.textContent));
    if (!cell) return null;
    const m = cell.textContent.replace(/,/g, "").match(/\d+/);
    return m ? m[0] : null;
  }).filter(Boolean).join(",");
}

const initial = bodyOrder();
const headers = query(doc, "th");
if (!headers.length) { console.log(`VERDICT: INCONCLUSIVE no th elements found${loadErrors.length ? " | " + loadErrors.join("; ") : ""}`); process.exit(0); }

// The uptime column: by header text, else the third column.
const pickHeader = () => {
  const hs = query(doc, "th");
  return hs.find((h) => /uptime/i.test(h.textContent)) || hs[2] || hs[0];
};
// The listener often sits on a button inside the th, and events do not
// propagate downward, so clicking the th alone would fire nothing. Prefer
// the innermost descendant that actually listens; fall back to the th so a
// delegated handler higher up still receives the bubble.
const pickClickable = (th) => {
  const ds = descendants(th);
  const listening = ds.find((d) => (d._listeners.click || []).length);
  if (listening) return listening;
  if ((th._listeners.click || []).length) return th;
  // Delegated handlers commonly read event.target.closest("button"), which
  // is null if the th is the target, so click what a user would click.
  const interactive = ds.find((d) => d.tagName === "button" || d.tagName === "a");
  return interactive || th;
};

let after = null, after2 = null, err = null;
try { pickClickable(pickHeader()).click(); after = bodyOrder(); } catch (e) { err = e.message; }
// Re-query: a re-render may have replaced the header nodes we just clicked.
try { pickClickable(pickHeader()).click(); after2 = bodyOrder(); } catch (e) { err = err || e.message; }

const ok = (o) => o === EXPECT_ASC || o === EXPECT_DESC;
let verdict, detail;
if (ok(after)) {
  verdict = "PASS";
  detail = `initial=[${initial}] click1=[${after}]${after2 && after2 !== after ? ` click2=[${after2}] toggles` : ""}`;
} else if (after === null || after === "") {
  verdict = "INCONCLUSIVE";
  detail = `no rows rendered after click; initial=[${initial}] err=${err || "none"}`;
} else {
  verdict = "FAIL";
  detail = `click1=[${after}] expected [${EXPECT_ASC}] or [${EXPECT_DESC}]`;
}
console.log(`VERDICT: ${verdict} ${detail}${loadErrors.length ? " | loadErrors: " + loadErrors.join("; ") : ""}`);
