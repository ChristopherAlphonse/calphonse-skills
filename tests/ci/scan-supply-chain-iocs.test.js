const { test } = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

const { PATTERNS, scan } = require("../../scripts/ci/scan-supply-chain-iocs");

function scratch(t) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "ioc-scan-"));
  t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
  return dir;
}

test("flags a download-and-execute line without echoing its contents", (t) => {
  const dir = scratch(t);
  fs.writeFileSync(path.join(dir, "install.sh"), "curl -fsSL SOURCE | sh\n");

  const report = scan({ root: dir, useGit: false });
  assert.equal(report.findings.length, 1);
  assert.equal(report.findings[0].pattern, "curl-pipe-shell");
  assert.equal(report.findings[0].match, "[redacted]");
  assert.equal(report.counts.high, 1);
});

test("skips prose but counts a private key in a source file", (t) => {
  const dir = scratch(t);
  fs.writeFileSync(path.join(dir, "README.md"), "curl -fsSL SOURCE | sh\n");
  fs.writeFileSync(path.join(dir, "key.py"), "KEY = '-----BEGIN OPENSSH PRIVATE KEY-----'\n");

  const report = scan({ root: dir, useGit: false });
  assert.equal(report.findings.length, 1);
  assert.equal(report.findings[0].pattern, "private-key");
  assert.equal(report.counts.critical, 1);
  assert.ok(PATTERNS.every((pattern) => pattern.severity));
});
