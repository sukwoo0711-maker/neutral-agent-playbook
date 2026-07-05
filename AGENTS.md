# AGENTS.md

This file is a thin compatibility layer for AI coding agents that look for
`AGENTS.md`. The source of truth is the neutral playbook in this repository.

Read first:

1. `README.md`
2. `docs/neutral-rules.md`
3. `templates/task-brief.md`

When working in this repository:

- Keep instructions harness-neutral.
- Prefer plain Markdown and JSON Schema over vendor-specific prompt syntax.
- Do not add secrets, internal source code, private logs, or customer data.
- Preserve the multi-agent review record in `verification/multi-agent-review.md`.
- Verify Markdown links and JSON syntax before committing.
