import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class WebWorkbenchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (ROOT / "web" / "index.html").read_text(encoding="utf-8")
        cls.css = (ROOT / "web" / "styles.css").read_text(encoding="utf-8")
        cls.js = (ROOT / "web" / "app.js").read_text(encoding="utf-8")

    def test_local_assets_are_linked(self):
        self.assertIn('href="styles.css"', self.html)
        self.assertIn('src="app.js"', self.html)
        self.assertNotRegex(self.html, r'https?://[^\s"\']+\.(?:js|css)')

    def test_all_static_js_ids_exist(self):
        static_ids = set(re.findall(r'id="([^"]+)"', self.html))
        used_ids = set(re.findall(r'\$\("#([A-Za-z][\w-]*)"\)', self.js))
        self.assertEqual(used_ids - static_ids, set())

    def test_core_workbench_capabilities_exist(self):
        for marker in ("renderPrompt", "evaluate", "localStorage", "navigator.clipboard", "Blob"):
            self.assertIn(marker, self.js)
        for section in ("交付规格", "素材绑定", "故事主轴", "整数秒时间轴", "声音与连续性"):
            self.assertIn(section, self.html)

    def test_responsive_and_reduced_motion_styles(self):
        self.assertIn("@media (max-width: 680px)", self.css)
        self.assertIn("@media (prefers-reduced-motion: reduce)", self.css)

    def test_github_pages_links_are_rewritten(self):
        self.assertIn("updateHostedLinks", self.js)
        self.assertIn('.github.io', self.js)
        self.assertIn("data-repo-link", self.html)


if __name__ == "__main__":
    unittest.main()
