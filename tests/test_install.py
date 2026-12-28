import tempfile
import unittest
from pathlib import Path

from install import available_skills, install_skills


class TestA2UISkills(unittest.TestCase):
    def test_skills_exist_and_install(self) -> None:
        skills = [p.name for p in available_skills()]
        self.assertIn("a2ui", skills)
        self.assertIn("a2ui-audit", skills)
        self.assertIn("a2ui-tokens", skills)
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            installed = install_skills(dest)
            self.assertEqual(len(installed), len(skills))
            for path in installed:
                self.assertTrue((path / "SKILL.md").exists())


if __name__ == "__main__":
    unittest.main()
