#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from promptlib import suggest_update


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a unified diff for a prompt update suggestion.")
    parser.add_argument("prompt_path")
    parser.add_argument("edited_text_path")
    args = parser.parse_args()

    print(suggest_update(Path(args.prompt_path), Path(args.edited_text_path)))


if __name__ == "__main__":
    main()
