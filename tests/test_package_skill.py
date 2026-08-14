import importlib.util
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("package_skill", ROOT / "tools" / "package_skill.py")
PACKAGE_SKILL = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
sys.modules[SPEC.name] = PACKAGE_SKILL
SPEC.loader.exec_module(PACKAGE_SKILL)


class PackageSkillTests(unittest.TestCase):
    def test_archive_contains_skill_and_resources(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "seedance-2-5-director.skill"
            count = PACKAGE_SKILL.build_archive(output)
            self.assertGreater(count, 100)
            with zipfile.ZipFile(output) as archive:
                names = set(archive.namelist())
            prefix = f"{PACKAGE_SKILL.SKILL_NAME}/"
            self.assertIn(f"{prefix}SKILL.md", names)
            self.assertIn(f"{prefix}references/director-8.md", names)
            self.assertIn(f"{prefix}tools/prompt_lint.py", names)
            self.assertIn(f"{prefix}web/index.html", names)

    def test_archive_excludes_runtime_cache(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "seedance-2-5-director.skill"
            PACKAGE_SKILL.build_archive(output)
            with zipfile.ZipFile(output) as archive:
                names = archive.namelist()
            self.assertFalse(any("__pycache__" in name or name.endswith(".pyc") for name in names))

    def test_archive_is_reproducible(self):
        with tempfile.TemporaryDirectory() as temp:
            first = Path(temp) / "first.skill"
            second = Path(temp) / "second.skill"
            PACKAGE_SKILL.build_archive(first)
            PACKAGE_SKILL.build_archive(second)
            self.assertEqual(first.read_bytes(), second.read_bytes())


if __name__ == "__main__":
    unittest.main()
