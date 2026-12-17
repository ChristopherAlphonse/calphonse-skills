import importlib.machinery
import json
import importlib.util
import tempfile
import unittest
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "scripts" / "install-swe-hook"


def load(home):
    loader = importlib.machinery.SourceFileLoader("install_swe_hook", str(PATH))
    mod = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    loader.exec_module(mod)
    mod.HOME = Path(home)
    mod.QUIET = True
    return mod


class KiroSteeringLink(unittest.TestCase):
    def test_links_once_and_keeps_a_file_you_wrote(self):
        with tempfile.TemporaryDirectory() as home:
            mod = load(home)
            link = Path(home) / ".kiro" / "steering" / "swe.md"
            mod.kiro(dry=True)
            self.assertFalse(link.exists())
            mod.kiro(dry=False)
            self.assertEqual(link.resolve(), Path(mod.SKILL).resolve())
            mod.kiro(dry=False)  # re-run is a no-op
            link.unlink()
            link.write_text("mine")
            mod.kiro(dry=False)
            self.assertEqual(link.read_text(), "mine")

    def test_replaces_a_dangling_link(self):
        with tempfile.TemporaryDirectory() as home:
            mod = load(home)
            link = Path(home) / ".kiro" / "steering" / "swe.md"
            link.parent.mkdir(parents=True)
            link.symlink_to(Path(home) / "gone" / "swe" / "SKILL.md")
            mod.kiro(dry=False)
            self.assertEqual(link.resolve(), Path(mod.SKILL).resolve())


class KiroSkillsAndRouter(unittest.TestCase):
    def test_links_every_skill_and_writes_the_global_router_hook(self):
        with tempfile.TemporaryDirectory() as home:
            mod = load(home)
            skills = Path(home) / ".kiro" / "skills"
            mine = skills / "swe"
            mine.mkdir(parents=True)  # a skill you installed yourself stays
            mod.kiro(dry=False)
            names = {p.parent.name for p in mod.REPO.glob("*/SKILL.md")}
            self.assertEqual({p.name for p in skills.iterdir()}, names)
            self.assertFalse(mine.is_symlink())
            hook = json.loads((Path(home) / ".kiro" / "hooks" / "calphonse-skills.json").read_text())
            self.assertEqual(hook["hooks"][0]["trigger"], "UserPromptSubmit")
            self.assertEqual(hook["hooks"][0]["action"]["command"], mod.ROUTE_HOOK)

    def test_rewrites_a_stale_router_path(self):
        with tempfile.TemporaryDirectory() as home:
            mod = load(home)
            path = Path(home) / ".kiro" / "hooks" / "calphonse-skills.json"
            path.parent.mkdir(parents=True)
            path.write_text('{"version": "v1", "hooks": [{"action": {"command": "/gone/route-hook"}}]}')
            mod.kiro(dry=False)
            self.assertIn(mod.ROUTE_HOOK, path.read_text())


class ClaudeSettings(unittest.TestCase):
    def test_removes_the_deleted_swe_hook_and_keeps_your_own(self):
        with tempfile.TemporaryDirectory() as home:
            mod = load(home)
            path = Path(home) / ".claude" / "settings.json"
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps({
                "model": "opus",
                "hooks": {
                    "SessionStart": [
                        {"hooks": [{"type": "command", "command": str(mod.REPO / "swe" / "hooks" / "activate")}]},
                        {"hooks": [{"type": "command", "command": "my-hook"}]},
                    ]
                },
            }))
            mod.claude(dry=False)
            data = json.loads(path.read_text())
            self.assertEqual(data["model"], "opus")
            self.assertEqual(len(data["hooks"]["SessionStart"]), 1)
            self.assertEqual(data["hooks"]["SessionStart"][0]["hooks"][0]["command"], "my-hook")
            self.assertIn("statusline", data["statusLine"]["command"])
            self.assertIn("python", data["statusLine"]["command"])

    def test_removes_the_old_hook_when_it_is_the_only_one(self):
        with tempfile.TemporaryDirectory() as home:
            mod = load(home)
            path = Path(home) / ".claude" / "settings.json"
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps({
                "hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "/old/checkout/swe/hooks/activate"}]}]}
            }))
            mod.claude(dry=False)
            data = json.loads(path.read_text())
            self.assertNotIn("hooks", data)

    def test_keeps_an_existing_status_line(self):
        with tempfile.TemporaryDirectory() as home:
            mod = load(home)
            path = Path(home) / ".claude" / "settings.json"
            path.parent.mkdir(parents=True)
            original = {"statusLine": {"type": "command", "command": "my-line"}}
            path.write_text(json.dumps(original))
            mod.claude(dry=False)
            self.assertEqual(json.loads(path.read_text()), original)

    def test_cleans_a_stale_windows_path(self):
        with tempfile.TemporaryDirectory() as home:
            mod = load(home)
            path = Path(home) / ".claude" / "settings.json"
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps({
                "hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": r"C:\old\swe\hooks\activate"}]}]}
            }))
            mod.claude(dry=False)
            self.assertNotIn("hooks", json.loads(path.read_text()))

    def test_keeps_a_swe_hook_whose_file_exists(self):
        with tempfile.TemporaryDirectory() as home:
            mod = load(home)
            path = Path(home) / ".claude" / "settings.json"
            path.parent.mkdir(parents=True)
            live = Path(home) / "swe" / "hooks" / "activate"
            live.parent.mkdir(parents=True)
            live.write_text("#!/bin/sh\n")
            path.write_text(json.dumps({
                "hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": str(live)}]}]}
            }))
            mod.claude(dry=False)
            self.assertEqual(len(json.loads(path.read_text())["hooks"]["SessionStart"]), 1)


if __name__ == "__main__":
    unittest.main()
