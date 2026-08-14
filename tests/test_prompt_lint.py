import importlib.util
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("prompt_lint", ROOT / "tools" / "prompt_lint.py")
PROMPT_LINT = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
sys.modules[SPEC.name] = PROMPT_LINT
SPEC.loader.exec_module(PROMPT_LINT)


class PromptLintTests(unittest.TestCase):
    def test_complete_prompt_has_no_errors(self):
        text = (ROOT / "examples" / "prompts" / "coffee-ad.txt").read_text(encoding="utf-8")
        result = PROMPT_LINT.lint_prompt(text, duration=15, platform="jimeng")
        self.assertEqual(result["summary"]["errors"], 0)
        self.assertGreaterEqual(result["score"], 85)

    def test_broken_prompt_finds_timeline_and_camera_errors(self):
        text = (ROOT / "examples" / "prompts" / "broken-prompt.txt").read_text(encoding="utf-8")
        result = PROMPT_LINT.lint_prompt(text, duration=15, platform="auto")
        rules = {item["rule"] for item in result["findings"] if item["level"] == "error"}
        self.assertIn("camera_conflict", rules)
        self.assertIn("duration", rules)

    def test_jimeng_reference_limit(self):
        refs = " ".join(f"@图片{i}只参考主体身份。" for i in range(1, 14))
        result = PROMPT_LINT.lint_prompt(refs, duration=5, platform="jimeng")
        self.assertTrue(any(item["rule"] == "platform_limit" for item in result["findings"]))

    def test_continuous_timeline(self):
        text = "第0秒镜头静止。0-3秒：人物走近。3-8秒：人物停下。环境声连续，最终停稳，身份保持一致。"
        result = PROMPT_LINT.lint_prompt(text, duration=8, platform="auto")
        timeline = [item for item in result["findings"] if item["rule"] == "timeline"]
        self.assertTrue(any(item["level"] == "pass" for item in timeline))

    def test_dialogue_pacing_warning(self):
        text = "第0秒人物站在门口。0-5秒：他说：“这是一个明显无法在五秒内自然说完而且还需要保留情绪停顿和表演反应的超长中文台词内容。”镜头固定，环境声连续，最终停稳。无字幕，身份保持一致。"
        result = PROMPT_LINT.lint_prompt(text, duration=5, platform="auto")
        self.assertTrue(any(item["rule"] == "dialogue_pacing" for item in result["findings"]))

    def test_dialogue_requires_subtitle_policy(self):
        text = "第0秒人物站定。0-5秒：他说：“回家吧。”镜头固定，环境声连续，最终停稳，身份保持一致。"
        result = PROMPT_LINT.lint_prompt(text, duration=5, platform="auto")
        self.assertTrue(any(item["rule"] == "subtitle_policy" for item in result["findings"]))


if __name__ == "__main__":
    unittest.main()
