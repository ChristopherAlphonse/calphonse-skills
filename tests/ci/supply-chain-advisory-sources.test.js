const { test } = require("node:test");
const assert = require("node:assert/strict");

const { SOURCES, buildReport } = require("../../scripts/ci/supply-chain-advisory-sources");

test("source catalog has unique ids and a purpose", () => {
  assert.ok(SOURCES.length > 0);
  assert.equal(new Set(SOURCES.map((source) => source.id)).size, SOURCES.length);
  assert.ok(SOURCES.every((source) => source.purpose));
});

test("refresh stamps the report without changing the source catalog", () => {
  const now = "2026-11-28T00:00:00.000Z";
  const report = buildReport({ refresh: true, now });

  assert.equal(report.generatedAt, now);
  assert.equal(report.checkedAt, now);
  assert.equal(report.refresh, true);
  assert.equal(report.sources.length, SOURCES.length);
  assert.equal(buildReport({ now }).checkedAt, null);
});
