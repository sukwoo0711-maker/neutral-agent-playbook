# Contributing

Contributions should keep the playbook neutral, public-safe, and easy for both
humans and AI agents to read.

## Rules

- Put canonical AI-facing guidance under `docs/ai/`.
- Keep product-specific adapters thin and referential.
- Use plain Markdown for procedures.
- Use YAML plus JSON Schema for repeatable rule registries.
- Add sources to `docs/evidence-index.md` when introducing a new practice.
- Update `verification/multi-agent-review.md` when changing recommendations.
- Do not add private data, proprietary source, credentials, or internal logs.

## Verification

Before proposing a change:

1. Check Markdown links when possible.
2. Validate JSON files.
3. Validate `docs/ai/rules.yaml` against `docs/ai/rules.schema.json` when a
   YAML schema validator is available.
4. Record any skipped verification.
