---
name: product-router
description: Use for product planning tasks such as PRD breakdown, roadmap planning, stakeholder alignment, and execution planning that should start from a reusable prompt template.
---

# Product Router

Use this skill when the user's task is primarily product planning or product operations.

## Trigger Conditions

- The request involves PRD drafting, requirement breakdown, roadmap planning, prioritization, or milestone design.
- The user wants a repeatable product prompt that can be reused and versioned.

## Workflow

1. Run `python3 scripts/select_prompt.py product "<task_hint>"` to choose the best product prompt.
2. Run `python3 scripts/preview_prompt.py <prompt_path>` to preview the chosen template.
3. Present a short plan summary before execution:
   - selected prompt
   - intended audience
   - expected output structure
4. If the user edits the prompt, keep the edited copy outside the prompt asset directory and run:
   `python3 scripts/suggest_update.py <prompt_path> <edited_text_path>`
5. Show the unified diff as a suggestion for human review. Do not rewrite the original file.

## Guardrails

- Keep the prompt asset library human-governed.
- Stay local-first unless a future version explicitly adds connectors.
- Prefer clear, auditable Markdown assets over hidden prompt state.
