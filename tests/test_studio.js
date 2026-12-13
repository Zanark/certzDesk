"use strict";
const assert = require("node:assert/strict");
const { matches, normalise, score } = require("../site/site.js");
const { parseStep } = require("../site/tour.js");
const card = { search: "Microsoft Azure Fundamentals AZ-900 Azure/AZ900",
  title: "Microsoft Certified: Azure Fundamentals", code: "AZ-900",
  provider: "Azure", cost: "azure_deferred", kind: "professional_certification", status: "active" };
for (const q of ["az900", "AZ-900", "AZ 900", "azure fundamentals", "Microsoft AZ900"]) {
  assert.equal(matches(card, { q }), true, q);
}
for (const q of ["az104", "aws", "+++", "azure snowflake"]) {
  assert.equal(matches(card, { q }), false, q);
}
assert.equal(matches(card, { provider: "Google" }), false);
assert.equal(matches(card, { status: "retired" }), false);
assert.equal(matches(card, { status: "active", provider: "Azure" }), true);
for (const q of ["AZ900", "AZ-900", "AZ 900"]) {
  assert.equal(matches(card, { q }, true), true);
  assert.equal(matches({ ...card, code: "DP-900", search: "Microsoft Azure DP-900" }, { q }, true), false);
}
assert.equal(score(card, "AZ 900"), 100);
assert.ok(score(card, "AZ900") > score({ ...card, code: "AZ-104", title: "Preparation for AZ900" }, "AZ900"));
assert.equal(normalise("AZ / 900"), "az900");

const vm = require("node:vm");
const fs = require("node:fs");
const formEvents = new Map();
const controls = Object.fromEntries(["q", "provider", "kind", "cost", "status", "sort"]
  .map(key => [key, { value: "" }]));
const form = { elements: { namedItem: key => controls[key] },
  addEventListener: (name, handler) => formEvents.set(name, handler) };
let appendCount = 0;
const grid = { appendChild: () => { appendCount++; } };
const cards = Array.from({ length: 154 }, (_, index) => ({
  dataset: { search: `credential ${index}`, title: `Credential ${index}`,
    code: `C-${index}`, provider: index % 2 ? "Google" : "Azure" },
  parentElement: grid, hidden: false
}));
const results = { textContent: "" };
const document = {
  documentElement: { dataset: {}, classList: { toggle() {} } },
  querySelector: selector => ({ ".filters": form, ".results": results,
    ".empty": { hidden: true } }[selector] || null),
  querySelectorAll: selector => selector === "[data-card]" ? cards : [],
  getElementById: () => null, addEventListener() {}
};
const windowFixture = { document, console, location: { href: "https://example.test/",
  search: "", hash: "" }, history: { replaceState() {} },
  localStorage: { getItem: () => null },
  matchMedia: () => ({ matches: false, addEventListener() {} }),
  addEventListener() {}, setTimeout: handler => handler() };
vm.runInNewContext(fs.readFileSync(require.resolve("../site/site.js"), "utf8"), {
  window: windowFixture, URL, URLSearchParams,
  FormData: function () { return Object.entries(controls).map(([key, control]) => [key, control.value]); }
});
assert.equal(cards.filter(item => !item.hidden).length, 154, "Every initial credential stays visible");
controls.provider.value = "Azure";
formEvents.get("input")();
assert.equal(cards.filter(item => !item.hidden).length, 77, "Every matching provider credential stays visible");
assert.equal(results.textContent, "77 of 154 credentials matched");
const unchangedAppends = appendCount;
formEvents.get("change")();
assert.equal(appendCount, unchangedAppends, "An unchanged filter must not reparent a focused result");
controls.provider.value = "";
formEvents.get("reset")();
assert.equal(cards.filter(item => !item.hidden).length, 154, "Reset restores the whole library");

for (const bad of [null, "", "-1", "12", "999", "1.5", "1x", "<script>"]) {
  assert.equal(parseStep(bad, 12), null, String(bad));
}
assert.equal(parseStep("0", 12), 0);
assert.equal(parseStep("11", 12), 11);
console.log("Studio search, complete-library visibility, filter caching and bounded tour links pass.");
