#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

from promptlib import preview_prompt


def main() -> None:
    parser = argparse.ArgumentParser(description="Preview a prompt file as structured JSON.")
    parser.add_argument("prompt_path")
    args = parser.parse_args()

    payload = preview_prompt(Path(args.prompt_path))
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
