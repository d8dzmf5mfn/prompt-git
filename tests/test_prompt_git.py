import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = REPO_ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from promptlib import load_plugin_manifest, load_prompt_file, preview_prompt, select_prompt, suggest_update  # type: ignore  # noqa: E402


class PromptGitRepositoryTests(unittest.TestCase):
    def test_plugin_manifest_has_expected_shape(self) -> None:
        manifest = load_plugin_manifest(REPO_ROOT / ".codex-plugin" / "plugin.json")
        self.assertEqual(manifest["name"], "prompt-git")
        self.assertEqual(manifest["version"], "0.1.0")
        self.assertEqual(manifest["skills"], "./skills/")
        self.assertEqual(manifest["interface"]["displayName"], "Prompt Git")
        self.assertEqual(manifest["interface"]["category"], "Developer Tools")
        self.assertEqual(manifest["interface"]["capabilities"], ["Interactive", "Read"])

    def test_prompt_file_contains_required_sections(self) -> None:
        prompt = load_prompt_file(REPO_ROOT / "prompts" / "engineering" / "code_review.md")
        self.assertEqual(
            list(prompt["sections"].keys()),
            ["purpose", "when_to_use", "inputs", "prompt", "expected_output", "update_notes"],
        )
        self.assertIn("代码审查", prompt["title"])

    def test_select_prompt_matches_engineering_and_product_keywords(self) -> None:
        engineering = select_prompt(REPO_ROOT / "prompts", "engineering", "请帮我做安全和性能代码审查")
        product = select_prompt(REPO_ROOT / "prompts", "product", "帮我拆解需求并输出PRD")
        self.assertEqual(engineering.name, "code_review.md")
        self.assertEqual(product.name, "prd_breakdown.md")

    def test_select_prompt_falls_back_to_category_default(self) -> None:
        engineering = select_prompt(REPO_ROOT / "prompts", "engineering", "一个完全没有命中的任务")
        product = select_prompt(REPO_ROOT / "prompts", "product", "another unmatched task")
        self.assertEqual(engineering.name, "code_review.md")
        self.assertEqual(product.name, "prd_breakdown.md")

    def test_preview_prompt_returns_structured_payload(self) -> None:
        preview = preview_prompt(REPO_ROOT / "prompts" / "product" / "roadmap_planning.md")
        self.assertEqual(preview["path"], "prompts/product/roadmap_planning.md")
        self.assertIn("路线图", preview["title"])
        self.assertIn("milestone", preview["sections"]["expected_output"])

    def test_suggest_update_generates_unified_diff_without_writing_source(self) -> None:
        original_path = REPO_ROOT / "prompts" / "engineering" / "debug_analysis.md"
        original_text = original_path.read_text(encoding="utf-8")

        with tempfile.NamedTemporaryFile("w", encoding="utf-8", delete=False) as handle:
            handle.write(original_text.replace("根因定位", "根因定位与修复优先级"))
            edited_path = Path(handle.name)

        diff_text = suggest_update(original_path, edited_path)

        self.assertIn("--- prompts/engineering/debug_analysis.md", diff_text)
        self.assertIn("+++ ", diff_text)
        self.assertIn("+1. 根因定位与修复优先级", diff_text)
        self.assertEqual(original_path.read_text(encoding="utf-8"), original_text)

    def test_cli_preview_outputs_json(self) -> None:
        result = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "scripts" / "preview_prompt.py"),
                str(REPO_ROOT / "prompts" / "engineering" / "code_review.md"),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        payload = json.loads(result.stdout)
        self.assertEqual(payload["path"], "prompts/engineering/code_review.md")


if __name__ == "__main__":
    unittest.main()
