# Neutral Agent Playbook

A harness-neutral playbook for using AI agents in engineering work without
depending on any single model, IDE, cloud agent, or vendor-specific prompt
format.

The playbook is designed for constrained engineering environments:

- embedded firmware and automation projects
- intranet or offline-first security policies
- limited token budgets
- human-reviewed changes
- traceability from requirement to code to test evidence

## Core Idea

Agents do better work when the task is small, the context is explicit, the
allowed actions are bounded, and the verification standard is known before
work begins.

This repository turns that idea into neutral, reusable documents:

- [Neutral Rules](docs/neutral-rules.md): the shared grammar.
- [AI Canonical Entrypoint](docs/ai/README.md): the source of truth for AI
  agents and human reviewers.
- [Prioritized Practices](docs/prioritized-practices.md): what to adopt first.
- [Evidence Index](docs/evidence-index.md): GitHub, YouTube, and documentation
  sources used to derive the practices.
- [Compatibility Matrix](docs/compatibility-matrix.md): what is known,
  unknown, and intentionally neutral across common AI coding tools.
- [Public Release Checklist](docs/public-release-checklist.md): what to run
  before publishing or tagging.
- [Multi-Agent Review](verification/multi-agent-review.md): scout, picker,
  positive reviewer, negative reviewer, and orchestrator records.
- [Templates](templates/): copyable task, implementation, and review formats.
- [Embedded Secure Intranet Example](examples/embedded-secure-intranet.md): a
  concrete profile for embedded work under restricted data movement.

## Neutral Task Grammar

Use plain Markdown or YAML-like sections. Avoid tool-specific commands unless
they are examples.

```text
role: <who the agent should act as>
goal: <one bounded outcome>
inputs: <files, logs, links, requirements, constraints>
constraints: <security, token, hardware, style, schedule>
allowed_actions: <read, edit, run tests, draft only, ask first>
output_format: <patch, report, table, checklist, issue, PR summary>
verification: <build, tests, review, traceability, quiz>
```

## Minimum Workflow

1. Define the task using the neutral grammar.
2. Ask for unknowns before implementation.
3. Split work until each task is reviewable.
4. Keep implementation notes while the agent works.
5. Require mechanical verification or explicit human review.
6. Record lessons in a local knowledge file.

## What This Is Not

This is not a wrapper around a specific AI harness. It does not require
Claude Code, Codex, Copilot, Cursor, Cline, Aider, LangGraph, or MCP. Those
tools can consume the playbook, but the playbook should still make sense to a
human reading it in a text editor.

## Quick Start

Copy [templates/task-brief.md](templates/task-brief.md) into your project and
fill in the sections. AI tools should start at [docs/ai/README.md](docs/ai/README.md).
For embedded or restricted environments, start from
[examples/embedded-secure-intranet.md](examples/embedded-secure-intranet.md).

For public release validation:

```bash
python scripts/validate_repo.py
```

## License

MIT. See [LICENSE](LICENSE).
