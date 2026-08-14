import importlib.util
import json
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("project_cli", ROOT / "tools" / "project_cli.py")
PROJECT_CLI = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
sys.modules[SPEC.name] = PROJECT_CLI
SPEC.loader.exec_module(PROJECT_CLI)


class ProjectCliTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.project = json.loads((ROOT / "projects" / "coffee-ad.project.json").read_text(encoding="utf-8"))

    def test_example_project_is_valid(self):
        self.assertEqual(PROJECT_CLI.validate_project(self.project), [])

    def test_render_contains_all_sections(self):
        output = PROJECT_CLI.render_project(self.project)
        for heading in ("【交付规格】", "【素材绑定】", "【一句话梗概】", "【起始状态】", "【时间轴】", "【全局声音】", "【连续性与结束状态】"):
            self.assertIn(heading, output)

    def test_gap_is_rejected(self):
        broken = json.loads(json.dumps(self.project, ensure_ascii=False))
        broken["beats"][1]["start"] = 4
        errors = PROJECT_CLI.validate_project(broken)
        self.assertTrue(any("不连续" in error for error in errors))

    def test_jimeng_asset_limit(self):
        broken = json.loads(json.dumps(self.project, ensure_ascii=False))
        broken["assets"] = [{"id": f"@图片{i}", "role": "身份"} for i in range(1, 14)]
        errors = PROJECT_CLI.validate_project(broken)
        self.assertTrue(any("12个" in error for error in errors))


if __name__ == "__main__":
    unittest.main()

