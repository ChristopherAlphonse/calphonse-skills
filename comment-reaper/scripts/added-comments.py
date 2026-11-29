#!/usr/bin/env python3
"""List comment-shaped lines ADDED by a branch: the only valid scope proof for comment-reaper.

  added-comments.py [--base REF] [--head REF] [--path P ...]
  added-comments.py --self-test

Output per hit: path:line<TAB>kind<TAB>text. Kinds: aaa, suppress, doc, line, prose (description keys, docstrings).
"""
import argparse
import re
import subprocess
import sys

SLASH = (".c", ".h", ".cc", ".cpp", ".cs", ".java", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".go", ".rs", ".swift", ".kt", ".php", ".scala", ".dart", ".tf")
HASH = (".py", ".sh", ".bash", ".zsh", ".rb", ".yml", ".yaml", ".toml", ".tf", ".r", ".pl", ".ex", ".exs")
SUPPRESS = re.compile(r"eslint-disable|@ts-ignore|@ts-expect-error|noqa|type:\s*ignore|pragma warning disable|SuppressWarnings|nolint|pylint:\s*disable|NOSONAR", re.I)
AAA = re.compile(r"^(arrange|act|assert)\b[\s:,.-]*$", re.I)


def tokens(path):
    t = []
    if path.endswith(SLASH):
        t += ["//", "/*", "*"]
    if path.endswith(HASH):
        t += ["#"]
    if path.endswith((".sql", ".lua", ".hs")):
        t += ["--"]
    if path.endswith((".html", ".xml", ".md")):
        t += ["<!--"]
    return t


def classify(path, text):
    s = text.strip()
    if s.startswith("#!"):
        return None
    for tok in tokens(path):
        if s.startswith(tok):
            body = s.lstrip("/#*-<!").strip().rstrip("*/ >-").strip()
            if SUPPRESS.search(s):
                return "suppress"
            if AAA.match(body):
                return "aaa"
            return "doc" if s.startswith(("/**", "*")) else "line"
        m = re.search(r"\s" + re.escape(tok) + r"\s", s) if tok in ("//", "#") else None
        if m:
            return "suppress" if SUPPRESS.search(s[m.start():]) else "line"
    return None


def added_lines(diff):
    path, new = None, 0
    for raw in diff.splitlines():
        if raw.startswith("+++ "):
            path = None if raw.endswith("/dev/null") else raw[6:]
        elif raw.startswith("@@"):
            new = int(re.search(r"\+(\d+)", raw).group(1))
        elif raw.startswith("+") and path:
            yield path, new, raw[1:]
            new += 1


DESC = re.compile(r"""^\s*["']?description["']?\s*[:=]""")
TRIPLE = re.compile(r'''"""|\'\'\'''')


def hits(diff):
    in_doc = {}
    for path, n, text in added_lines(diff):
        kind = classify(path, text)
        if not kind and path.endswith(".py"):
            odd = len(TRIPLE.findall(text)) % 2 == 1
            if in_doc.get(path) or odd or TRIPLE.match(text.strip()):
                kind = "prose"
            if odd:
                in_doc[path] = not in_doc.get(path)
        elif not kind and DESC.match(text):
            kind = "prose"
        if kind:
            yield f"{path}:{n}\t{kind}\t{text.strip()}"


def self_test():
    diff = """--- a/a.py
+++ b/a.py
@@ -1,0 +5,4 @@
+x = 1  # noqa
+# Arrange
+# real comment
+y = 2
--- a/b.ts
+++ b/b.ts
@@ -0,0 +1,2 @@
+// Assert
+const z = 3;
--- a/c.tf
+++ b/c.tf
@@ -0,0 +1,1 @@
+  description = "see main.tf"
--- a/d.py
+++ b/d.py
@@ -0,0 +1,4 @@
+def f():
+    \"\"\"Open.
+    body line
+    close.\"\"\"
"""
    got = list(hits(diff))
    assert got == ["a.py:5\tsuppress\tx = 1  # noqa", "a.py:6\taaa\t# Arrange", "a.py:7\tline\t# real comment", "b.ts:1\taaa\t// Assert",
           'c.tf:1\tprose\tdescription = "see main.tf"', 'd.py:2\tprose\t"""Open.', "d.py:3\tprose\tbody line", 'd.py:4\tprose\tclose."""'], got
    print("ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base")
    ap.add_argument("--head", default="HEAD")
    ap.add_argument("--path", nargs="*", default=[])
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    base = a.base
    if not base:
        r = subprocess.run(["git", "symbolic-ref", "--short", "refs/remotes/origin/HEAD"], capture_output=True, text=True)
        base = r.stdout.strip() or "origin/main"
    r = subprocess.run(["git", "diff", "-U0", f"{base}...{a.head}", "--", *a.path], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"git diff failed (base {base}): {r.stderr.strip()}")
    print("\n".join(hits(r.stdout)))


if __name__ == "__main__":
    main()
