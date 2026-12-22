"""Installer test: runs bin/install-skill.js against a temporary HOME."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

INSTALLER = Path(__file__).resolve().parents[2] / "bin" / "install-skill.js"


def install(home):
    env = {**os.environ, "HOME": str(home), "USERPROFILE": str(home)}
    subprocess.run(["node", str(INSTALLER), "install"], env=env, check=True,
                   capture_output=True, encoding="utf-8")


@unittest.skipUnless(shutil.which("node") and INSTALLER.exists(), "needs node and the package checkout")
class InstallSkillTest(unittest.TestCase):
    def test_copies_scripts_and_references(self):
        with tempfile.TemporaryDirectory() as home:
            (Path(home) / ".claude").mkdir()
            install(home)
            skill = Path(home) / ".claude" / "skills" / "outlook"
            self.assertTrue((skill / "scripts" / "draft.py").is_file())
            self.assertTrue((skill / "references" / "outlook-email.md").is_file())
            self.assertIn(str(skill / "references"), (skill / "SKILL.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
