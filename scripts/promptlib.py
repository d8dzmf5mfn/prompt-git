from __future__ import annotations

import difflib
import json
from pathlib import Path
from typing import Dict, Iterable


REQUIRED_SECTIONS = [
    "purpose",
    "when_to_use",
    "inputs",
    "prompt",
    "expected_output",
    "update_notes",
]

DEFAULT_PROMPTS = {
    "engineering": "code_review.md",
    "product": "prd_breakdown.md",
}

KEYWORD_RULES = {
    "engineering": {
        "code_review.md": ["review", "审查", "代码审查", "security", "安全", "性能", "quality", "重构"],
        "debug_analysis.md": ["debug", "报错", "异常", "错误", "stack", "trace", "根因", "crash", "故障"],
    },
    "product": {
        "prd_breakdown.md": ["prd", "需求", "拆解", "user story", "story", "规格", "feature brief"],
        "roadmap_planning.md": ["roadmap", "路线图", "里程碑", "milestone", "季度", "规划", "priority"],
    },
}


def load_plugin_manifest(manifest_path: Path) -> dict:
    return json.loads(manifest_path.read_text(encoding="utf-8"))


def _repo_root_from(path: Path) -> Path:
    for candidate in [path] + list(path.parents):
        if (candidate / ".codex-plugin" / "plugin.json").exists():
            return candidate
    return Path.cwd()


def _as_repo_relative(path: Path) -> str:
    repo_root = _repo_root_from(path.resolve())
    try:
        return path.resolve().relative_to(repo_root).as_posix()
    except ValueError:
        return path.resolve().as_posix()


def _normalize_heading(heading: str) -> str:
    return heading.strip().lower().replace(" ", "_")


def load_prompt_file(prompt_path: Path) -> dict:
    lines = prompt_path.read_text(encoding="utf-8").splitlines()
    if not lines or not lines[0].startswith("# "):
        raise ValueError(f"Prompt file must start with a title heading: {prompt_path}")

    title = lines[0][2:].strip()
    sections: Dict[str, str] = {}
    current_section: str | None = None
    buffer: list[str] = []

    def flush() -> None:
        nonlocal buffer, current_section
        if current_section is not None:
            sections[current_section] = "\n".join(buffer).strip()
        buffer = []

    for line in lines[1:]:
        if line.startswith("## "):
            flush()
            current_section = _normalize_heading(line[3:])
        else:
            buffer.append(line)
    flush()

    missing = [section for section in REQUIRED_SECTIONS if section not in sections]
    if missing:
        raise ValueError(f"Prompt file missing sections {missing}: {prompt_path}")

    ordered_sections = {section: sections[section] for section in REQUIRED_SECTIONS}
    return {
        "title": title,
        "path": _as_repo_relative(prompt_path),
        "sections": ordered_sections,
    }


def _score_prompt(filename: str, task_hint: str, keywords: Iterable[str]) -> int:
    score = 0
    normalized_hint = task_hint.lower()
    stem = Path(filename).stem.lower()
    if stem in normalized_hint:
        score += 3
    for keyword in keywords:
        if keyword.lower() in normalized_hint:
            score += 2
    return score


def select_prompt(prompts_root: Path, category: str, task_hint: str = "") -> Path:
    if category not in KEYWORD_RULES:
        raise ValueError(f"Unsupported category: {category}")

    category_root = prompts_root / category
    if not category_root.exists():
        raise FileNotFoundError(f"Prompt category does not exist: {category_root}")

    best_filename = DEFAULT_PROMPTS[category]
    best_score = -1
    for filename, keywords in KEYWORD_RULES[category].items():
        score = _score_prompt(filename, task_hint, keywords)
        if score > best_score:
            best_filename = filename
            best_score = score
    return category_root / best_filename


def preview_prompt(prompt_path: Path) -> dict:
    return load_prompt_file(prompt_path)


def suggest_update(original_path: Path, edited_path: Path) -> str:
    original_text = original_path.read_text(encoding="utf-8").splitlines()
    edited_text = edited_path.read_text(encoding="utf-8").splitlines()
    diff = difflib.unified_diff(
        original_text,
        edited_text,
        fromfile=_as_repo_relative(original_path),
        tofile=_as_repo_relative(edited_path),
        lineterm="",
    )
    return "\n".join(diff)
