import importlib.machinery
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


if __name__ == "__main__":
    unittest.main()
