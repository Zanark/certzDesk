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
for (const bad of [null, "", "-1", "12", "999", "1.5", "1x", "<script>"]) {
  assert.equal(parseStep(bad, 12), null, String(bad));
}
assert.equal(parseStep("0", 12), 0);
assert.equal(parseStep("11", 12), 11);
console.log("Studio search, ranking, combined status filters and bounded tour links pass.");
