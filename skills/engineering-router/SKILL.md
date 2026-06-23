---
name: engineering-router
description: Use for engineering tasks such as code review, debugging, root-cause analysis, and test design that should start from a reusable prompt template.
---

# Engineering Router

Use this skill when the user's task is primarily software engineering work.

## Trigger Conditions

- The request involves code review, defect analysis, debugging, test design, API design, or implementation quality.
- The user would benefit from a reusable prompt asset instead of an ad-hoc one-off instruction.

## Workflow

1. Run `python3 scripts/select_prompt.py engineering "<task_hint>"` to choose the best engineering prompt.
2. Run `python3 scripts/preview_prompt.py <prompt_path>` to preview the chosen template.
3. Present a short plan summary before execution:
   - selected prompt
   - why it matches
   - expected output structure
4. If the user edits the prompt, store the edited version separately and run:
   `python3 scripts/suggest_update.py <prompt_path> <edited_text_path>`
5. Show the diff as an update suggestion. Never overwrite the source prompt automatically.

## Guardrails

- Treat prompt files in `prompts/engineering/` as versioned assets.
- Do not auto-commit changes.
- Do not bypass the preview step.
