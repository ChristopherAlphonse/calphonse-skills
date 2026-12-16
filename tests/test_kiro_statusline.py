import hashlib, json, os, subprocess, sys, tempfile, unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "kiro-statusline"


def meta(key, value):
    return json.dumps({"payload": {"type": "session_metadata", "key": key, "value": value}})


class KiroStatusline(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name) / "home"
        self.folder = Path(self.tmp.name) / "proj"
        self.folder.mkdir()

    def session(self, name, model, lines, mtime):
        digest = hashlib.sha256(str(self.folder.resolve()).encode()).hexdigest()[:16]
        d = self.home / ".kiro" / "sessions" / digest / name
        d.mkdir(parents=True)
        (d / "session.json").write_text(json.dumps({"modelId": model, "effortLevel": "high"}))
        (d / "messages.jsonl").write_text("\n".join(lines) + "\n")
        os.utime(d / "session.json", (mtime, mtime))

    def run_script(self, *args):
        env = {**os.environ, "HOME": str(self.home)}
        return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, env=env)

    def test_no_session_prints_nothing(self):
        run = self.run_script(str(self.folder))
        self.assertEqual((run.stdout, run.stderr, run.returncode), ("", "", 0))

    def test_newest_session_and_latest_metadata_win(self):
        self.session("sess_old", "old-model", [meta("contextUsage", {"usagePercentage": 90})], 1000)
        self.session("sess_new", "new-model", [
            meta("contextUsage", {"usagePercentage": 10.4}),
            meta("creditSplit", {"main": 1.0, "delegated": 0.5, "auxiliary": 0.25}),
            "not json",
            meta("contextUsage", {"usagePercentage": 42.6}),
        ], 2000)
        run = self.run_script(str(self.folder))
        self.assertEqual(run.stderr, "")
        self.assertEqual(run.stdout, "new-model | high | proj | ctx 43% | 1.75 credits")

    def test_missing_metadata_is_omitted(self):
        self.session("sess_a", "m", ["{}"], 1000)
        self.assertEqual(self.run_script(str(self.folder)).stdout, "m | high | proj")


if __name__ == "__main__":
    unittest.main()
