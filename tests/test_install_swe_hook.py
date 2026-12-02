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


if __name__ == "__main__":
    unittest.main()
