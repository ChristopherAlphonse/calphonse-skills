import re, unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SKILLS = sorted(p.parent.name for p in REPO.glob("*/SKILL.md"))


def frontmatter(skill):
    text = (REPO / skill / "SKILL.md").read_text()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return dict(re.findall(r"^([a-z-]+):\s*(.*)$", m.group(1), re.M)) if m else {}


class RepoIndex(unittest.TestCase):
    def test_every_skill_name_matches_its_folder_and_has_a_description(self):
        for skill in SKILLS:
            with self.subTest(skill=skill):
                fm = frontmatter(skill)
                self.assertEqual(fm.get("name"), skill)
                self.assertTrue(fm.get("description", "").strip())

    def test_agents_index_lists_every_skill_and_only_real_ones(self):
        listed = re.findall(r"^\| \[([^\]]+)\]\(([^)]+)/SKILL\.md\)", (REPO / "AGENTS.md").read_text(), re.M)
        names = {n for n, _ in listed}
        self.assertEqual(names, set(SKILLS), f"missing {set(SKILLS) - names}, stale {names - set(SKILLS)}")
        for name, folder in listed:
            self.assertEqual(name, folder)

    def test_readme_links_only_real_skills(self):
        linked = set(re.findall(r"\]\(([a-z0-9-]+)/SKILL\.md\)", (REPO / "README.md").read_text()))
        self.assertEqual(linked - set(SKILLS), set())


if __name__ == "__main__":
    unittest.main()
