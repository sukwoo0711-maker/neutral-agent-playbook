# Compatibility Matrix

This matrix records what the playbook assumes across common AI coding tools.
It is not a guarantee of identical behavior.

| Tool or Pattern | Can Read Markdown Guidance | Can Use Neutral Task Brief | Native Rule File | Tool Access Model | Notes |
| --- | --- | --- | --- | --- | --- |
| Human reviewer | Yes | Yes | None | Manual | Baseline reader. |
| OpenAI Codex | Yes | Yes | `AGENTS.md` | CLI/app/cloud permissions | Keep `AGENTS.md` as adapter pointing to `docs/ai/`. |
| GitHub Copilot coding agent | Yes | Yes | repository instructions / AGENTS-style guidance | GitHub Actions/cloud agent/MCP | Prefer issue/PR workflow and branch protection. |
| Claude Code | Yes | Yes | `CLAUDE.md` / memory docs | local commands/files with approval model | Use adapter only if needed; keep canonical rules neutral. |
| Cursor | Yes | Yes | Cursor rules | IDE-controlled | Do not rely on MDC-only fields in canonical docs. |
| Cline | Yes | Yes | `.clinerules` | plan/act, tool approvals, checkpoints | Plan-before-act maps well to this playbook. |
| Aider | Yes | Yes | conventions file | local git repo | Treat convention docs as read-only context. |
| LangGraph-style workflow | Yes | Yes | application-specific | explicit graph/tools/state | Use for durable orchestration, not as a requirement. |
| MCP server | No by itself | Indirectly | protocol schemas | host grants tools/resources | Treat as tool boundary with least privilege. |

## Compatibility Rules

- Canonical rules live in `docs/ai/`.
- Product-specific adapters may point to canonical rules, but must not duplicate
  or override them.
- If a tool cannot enforce a rule, the human workflow must enforce it.
- Approval, memory, and tool permission semantics differ by tool. Record those
  differences before using the playbook as a team standard.

## Unknowns

- Exact instruction precedence differs across products and versions.
- Some tools may silently ignore long or deeply nested instructions.
- Some tools cannot validate YAML/JSON without extra local commands.
- Cloud agents may have different network, filesystem, and secret handling
  policies than local agents.
