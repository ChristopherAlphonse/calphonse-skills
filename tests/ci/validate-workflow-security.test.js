const { test } = require("node:test");
const assert = require("node:assert/strict");

const { validateText } = require("../../scripts/ci/validate-workflow-security");

const sha = "a".repeat(40);

test("accepts a pinned workflow with a scheduled job", () => {
  const text = `name: sample
on:
  schedule:
    - cron: '0 0 * * *'
concurrency:
  group: sample
jobs:
  scan:
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@${sha} # v7.0.1
        with:
          persist-credentials: false
`;
  assert.deepEqual(validateText(text, "sample.yml"), []);
});

test("rejects loose actions, token persistence and broad permissions", () => {
  const text = `name: sample
on:
  schedule:
    - cron: '0 0 * * *'
permissions: write-all
jobs:
  scan:
    steps:
      - uses: actions/checkout@main
`;
  const issues = validateText(text, "sample.yml");

  assert.ok(issues.some((issue) => issue.includes("not pinned")));
  assert.ok(issues.some((issue) => issue.includes("version comment")));
  assert.ok(issues.some((issue) => issue.includes("token")));
  assert.ok(issues.some((issue) => issue.includes("write permissions")));
  assert.ok(issues.some((issue) => issue.includes("timeout")));
  assert.ok(issues.some((issue) => issue.includes("concurrency")));
});
