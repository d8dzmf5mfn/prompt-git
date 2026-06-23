#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from promptlib import select_prompt


def main() -> None:
    parser = argparse.ArgumentParser(description="Select the best prompt file for a task hint.")
    parser.add_argument("category", choices=["engineering", "product"])
    parser.add_argument("task_hint", nargs="?", default="")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    result = select_prompt(repo_root / "prompts", args.category, args.task_hint)
    print(result.resolve())


if __name__ == "__main__":
    main()
