import importlib.util
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("recipe_cli", ROOT / "tools" / "recipe_cli.py")
RECIPE_CLI = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
sys.modules[SPEC.name] = RECIPE_CLI
SPEC.loader.exec_module(RECIPE_CLI)


class RecipeCliTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.recipes = RECIPE_CLI.load_library()["recipes"]

    def test_library_has_broad_coverage(self):
        self.assertGreaterEqual(len(self.recipes), 30)
        categories = {recipe["category"] for recipe in self.recipes}
        self.assertTrue({"automotive", "beauty", "industrial", "narrative", "editing", "medical", "festival"}.issubset(categories))

    def test_filter_by_category(self):
        result = RECIPE_CLI.filter_recipes(self.recipes, category="automotive")
        self.assertTrue(result)
        self.assertTrue(all(recipe["category"] == "automotive" for recipe in result))

    def test_recommend_automotive(self):
        ranked = RECIPE_CLI.recommend(self.recipes, "15秒汽车山路广告", duration=15, aspect="16:9")
        self.assertTrue(ranked)
        self.assertEqual(ranked[0][1]["category"], "automotive")

    def test_recommend_video_edit(self):
        ranked = RECIPE_CLI.recommend(self.recipes, "局部编辑替换产品", duration=12)
        self.assertTrue(any(recipe["task"] == "video-edit" for _, recipe in ranked[:5]))

    def test_recommend_live_commerce(self):
        ranked = RECIPE_CLI.recommend(self.recipes, "15秒直播带货商品讲解", duration=15, aspect="9:16")
        self.assertTrue(ranked)
        self.assertEqual(ranked[0][1]["category"], "live-commerce")

    def test_recommend_medical_safety(self):
        ranked = RECIPE_CLI.recommend(self.recipes, "医疗器械患者使用科普", duration=20)
        self.assertTrue(ranked)
        self.assertEqual(ranked[0][1]["category"], "medical")


if __name__ == "__main__":
    unittest.main()
