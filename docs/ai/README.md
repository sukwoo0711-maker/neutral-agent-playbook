# AI Canonical Entrypoint

This directory is the canonical source for AI-facing guidance in this
repository. Product-specific files such as `AGENTS.md`, `CLAUDE.md`, or
editor-specific rule files may point here, but they must not become the source
of truth.

## Read Order

1. `docs/ai/README.md`
2. `docs/ai/task-protocol.md`
3. `docs/ai/rules.yaml`
4. `docs/ai/security-boundaries.md`
5. `docs/ai/verification.md`

## Operating Principles

- Use plain Markdown and YAML.
- Keep instructions understandable without a specific AI harness.
- Keep public examples free of secrets, private hostnames, internal logs, and
  customer data.
- Treat agents as draft workers and reviewers, not owners of final decisions.
- Prefer small context packs, explicit assumptions, and observable evidence.
- Record multi-agent review summaries, not private chain-of-thought or hidden
  prompts.

## Conflict Resolution

When rules conflict:

1. More specific scope wins.
2. `MUST_NOT` outranks `MUST`, which outranks `SHOULD`, which outranks `MAY`.
3. Newer approved documents win when specificity and level are equal.
4. Security boundaries override productivity guidance.

## Minimal Agent Contract

```text
role: bounded specialist
goal: complete one reviewable outcome
inputs: declared files, logs, links, requirements, and constraints
allowed_actions: explicitly listed actions only
verification: evidence required before completion
```
