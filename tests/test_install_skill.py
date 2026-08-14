import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("install_skill", ROOT / "tools" / "install_skill.py")
INSTALL_SKILL = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
sys.modules[SPEC.name] = INSTALL_SKILL
SPEC.loader.exec_module(INSTALL_SKILL)


class InstallSkillTests(unittest.TestCase):
    def test_dry_run_does_not_create_destination(self):
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / INSTALL_SKILL.SKILL_NAME
            operations = INSTALL_SKILL.install(destination, dry_run=True)
            self.assertFalse(destination.exists())
            self.assertTrue(any("SKILL.md" in item for item in operations))

    def test_install_copies_required_resources(self):
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / INSTALL_SKILL.SKILL_NAME
            INSTALL_SKILL.install(destination)
            self.assertTrue((destination / "SKILL.md").is_file())
            self.assertTrue((destination / "references" / "director-8.md").is_file())
            self.assertTrue((destination / "tools" / "prompt_lint.py").is_file())
            self.assertTrue((destination / "web" / "index.html").is_file())

    def test_existing_destination_requires_force(self):
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / INSTALL_SKILL.SKILL_NAME
            destination.mkdir()
            with self.assertRaises(FileExistsError):
                INSTALL_SKILL.install(destination)

    def test_custom_target_requires_path(self):
        with self.assertRaises(ValueError):
            INSTALL_SKILL.resolve_destination("custom", None)

    def test_rejects_broad_or_misnamed_destination(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                INSTALL_SKILL.install(Path(temp) / "wrong-name", dry_run=True)


if __name__ == "__main__":
    unittest.main()
