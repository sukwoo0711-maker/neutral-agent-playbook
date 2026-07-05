# Evidence Index

Sources were selected for practical agent workflow guidance, open-source
signals, and relevance to constrained engineering environments. Product
specific ideas are translated into neutral rules in this repository.

Authority levels:

- High: official documentation, official product/blog page, or maintained
  project repository.
- Medium: respected practitioner talk, YouTube talk, or community discussion
  with clear operational lessons.
- Low: anecdotal or secondary summary.

## GitHub, Docs, and Official Sources

| Source | Type | Authority | Relevant Neutral Lesson |
| --- | --- | --- | --- |
| GitHub Copilot coding agent announcement: https://github.blog/news-insights/product-news/github-copilot-meet-the-new-coding-agent/ | Blog | High | Agents should work in branches/PRs, preserve human review, and log validation steps. |
| GitHub WRAP guide: https://github.blog/ai-and-ml/github-copilot/wrap-up-your-backlog-with-github-copilot-coding-agent/ | Blog | High | Write effective issues, refine instructions, keep tasks atomic, pair with the agent. |
| GitHub Copilot task best practices: https://docs.github.com/copilot/how-tos/agents/copilot-coding-agent/best-practices-for-using-copilot-to-work-on-tasks | Docs | High | Repository instructions and runnable validation improve agent output. |
| GitHub MCP concept docs: https://docs.github.com/en/copilot/concepts/context/mcp | Docs | High | Standard tool/context interfaces reduce integration fragmentation. |
| GitHub MCP server: https://github.com/github/github-mcp-server | GitHub | High | Expose platform actions through a standard server boundary instead of custom per-agent glue. |
| GitHub Octoverse 2025: https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/ | Blog | High | AI and agents are mainstream, but impact claims still need careful evidence. |
| OpenAI Codex best practices: https://developers.openai.com/codex/learn/best-practices | Docs | High | Treat coding agents as configurable teammates with planning, validation, and automation habits. |
| OpenAI Codex AGENTS.md guide: https://developers.openai.com/codex/guides/agents-md | Docs | High | Persistent repository guidance helps set consistent expectations. |
| OpenAI Codex GitHub code review: https://developers.openai.com/codex/integrations/github | Docs | High | Automated review should focus on serious issues and follow repository guidance. |
| OpenAI Codex prompting: https://developers.openai.com/codex/prompting | Docs | High | Include relevant files, references, and output expectations; keep context explicit. |
| Claude Code overview: https://docs.anthropic.com/en/docs/claude-code/overview | Docs | High | Agentic coding tools read code, edit files, run commands, and need boundaries. |
| Claude Code common workflows: https://docs.anthropic.com/en/docs/claude-code/common-workflows | Docs | High | Exploration, bug fixing, refactoring, and testing benefit from structured workflows. |
| Claude Code subagents: https://docs.anthropic.com/en/docs/claude-code/sub-agents | Docs | High | Specialized roles work best with clear descriptions and bounded responsibilities. |
| Claude skill best practices: https://docs.claude.com/en/docs/agents-and-tools/agent-skills/best-practices | Docs | High | Keep references shallow and directly linked to reduce incomplete context loading. |
| AGENTS.md open format: https://agents.md/ | Standard site | High | Plain Markdown can provide predictable guidance across many coding agents. |
| Model Context Protocol organization: https://github.com/modelcontextprotocol | GitHub | High | MCP is an open interface for connecting tools and data sources to LLM applications. |
| MCP specification repo: https://github.com/modelcontextprotocol/modelcontextprotocol | GitHub | High | Use schemas/specifications when interoperability matters. |
| MCP servers repo: https://github.com/modelcontextprotocol/servers | GitHub | High | Prefer reusable tool servers over one-off agent integrations. |
| LangGraph repo: https://github.com/langchain-ai/langgraph | GitHub | High | Durable execution and human-in-the-loop are core patterns for long-running agents. |
| LangGraph overview: https://docs.langchain.com/oss/python/langgraph/overview | Docs | High | Orchestration should support interrupts, recovery, and human inspection. |
| Aider conventions docs: https://aider.chat/docs/usage/conventions.html | Docs | High | Keep convention files read-only and cacheable when possible. |
| Aider conventions repo: https://github.com/Aider-AI/conventions | GitHub | Medium | Community convention files show portable natural-language guidance patterns. |
| Cline repo: https://github.com/cline/cline | GitHub | High | Project rules, plan/act separation, and skills are common coding-agent patterns. |
| Promptfoo repo: https://github.com/promptfoo/promptfoo | GitHub | High | Prompts, agents, and RAG systems need repeatable tests and red-team checks. |
| GitHub Copilot cloud agent best results: https://docs.github.com/en/copilot/tutorials/cloud-agent/get-the-best-results | Docs | High | Use research-plan-iterate flows and avoid delegating sensitive or broad domain-heavy work blindly. |
| GitHub custom code review instructions: https://docs.github.com/en/copilot/tutorials/customize-code-review | Docs | High | Keep review instructions short, specific, path-aware, and iteratively refined. |
| GitHub code review instruction guide: https://github.blog/ai-and-ml/github-copilot/unlocking-the-full-power-of-copilot-code-review-master-your-instructions-files/ | Blog | High | Very long instruction files reduce reliability; use headings, bullets, examples, and direct commands. |
| GitHub custom agents configuration: https://docs.github.com/en/copilot/reference/custom-agents-configuration | Docs | High | Role profiles should declare responsibilities, tools, and boundaries. |
| GitHub MCP server guide: https://github.blog/ai-and-ml/generative-ai/a-practical-guide-on-how-to-use-the-github-mcp-server/ | Blog | High | Prefer read-only mode and selective toolsets before broad tool access. |
| GitHub secret scanning with MCP server: https://docs.github.com/en/code-security/how-tos/use-ghas-with-ai-coding-agents/scan-for-secrets-with-github-mcp-server | Docs | High | Secret scanning can be part of pre-commit or PR verification, but it is not the sole system of record. |
| GitHub AGENTS.md lessons: https://github.blog/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories/ | Blog | High | Effective agent guidance is concrete, role-specific, bounded, and example-driven. |
| Anthropic Claude Code best practices: https://code.claude.com/docs/en/best-practices | Docs | High | Give agents a way to verify success: tests, builds, diffs, screenshots, or other pass/fail signals. |
| Anthropic team Claude Code usage PDF: https://www-cdn.anthropic.com/58284b19e702b49db9302d5b6f135ad8871e7658.pdf | Docs | High | Teams document repeat workflows and use controlled tool layers for sensitive systems. |
| Anthropic multi-agent research system: https://www.anthropic.com/engineering/multi-agent-research-system | Blog | High | Multi-agent breadth helps research, but token cost rises and tightly coupled coding needs supervision. |
| Anthropic long-running agent harnesses: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents | Blog | High | Long tasks need progress artifacts, feature checklists, and clean restart points. |
| Anthropic long-running app harness design: https://www.anthropic.com/engineering/harness-design-long-running-apps | Blog | High | Planner, generator, and evaluator roles improve long-running work when artifacts are structured. |
| Anthropic context engineering: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents | Blog | High | Prefer just-in-time context loading over dumping every document into the prompt. |
| Anthropic code execution with MCP: https://www.anthropic.com/engineering/code-execution-with-mcp | Blog | High | Use code or tools to filter large results and return compact summaries to the model. |
| Anthropic building effective agents: https://www.anthropic.com/engineering/building-effective-agents | Blog | High | Use deterministic workflows when they are sufficient; reserve agent loops for uncertain paths. |
| Anthropic writing tools for agents: https://www.anthropic.com/engineering/writing-tools-for-agents | Blog | High | Tool descriptions, schemas, errors, and transcripts should be iteratively improved. |
| Cline Memory Bank: https://docs.cline.bot/best-practices/memory-bank | Docs | High | Long-running sessions need durable notes for current state, decisions, and progress. |
| Cline Plan and Act: https://docs.cline.bot/core-workflows/plan-and-act | Docs | High | Separate planning/exploration from editing for safer implementation. |
| Cline Checkpoints: https://docs.cline.bot/core-workflows/checkpoints | Docs | High | Autonomy needs rollback points such as checkpoints, branches, or worktrees. |
| Continue rules: https://docs.continue.dev/customize/rules | Docs | Medium | Separate shared rules, local rules, models, and tool configuration. |
| AutoGen repo: https://github.com/microsoft/autogen | GitHub | Medium | Multi-agent conversation patterns are useful, but framework lifecycle should be checked before adoption. |
| Microsoft Agent Framework: https://github.com/microsoft/agent-framework | GitHub | Medium | Keep orchestration, state, and tool interfaces separable so the harness can be replaced. |
| CrewAI repo: https://github.com/crewAIInc/crewAI | GitHub | High | Distinguish role-playing autonomous agents from deterministic flows. |
| CrewAI examples: https://github.com/crewAIInc/crewAI-examples | GitHub | Medium | Treat examples as pattern catalogs, not required dependencies. |
| LangGraph multi-agent guide: https://docs.langchain.com/oss/python/langchain/multi-agent | Docs | High | Supervisor, subagent, and handoff patterns should have explicit routing and state boundaries. |
| LangGraph swarm: https://github.com/langchain-ai/langgraph-swarm-py | GitHub | Medium | Handoffs should pass compact task briefs, not private reasoning traces. |
| MCP getting started: https://modelcontextprotocol.io/docs/getting-started/intro | Docs | High | MCP standardizes access to tools and data, but consent, authentication, and privacy remain design work. |
| MCP security best practices: https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices | Docs | High | Avoid token passthrough, validate audience, authorize per tool, and log actions. |
| NSA MCP security considerations: https://www.nsa.gov/Portals/75/documents/Cybersecurity/CSI_MCP_SECURITY.pdf | Docs | High | Enterprise MCP use needs defensive controls such as allowlists, proxies, sandboxes, logging, and policy enforcement. |
| Simon Willison on coding agents: https://simonwillison.net/2025/Jun/18/coding-agents/ | Blog | High | Coding agents amplify skilled operators; outputs remain untrusted patches. |
| Simon Willison lethal trifecta: https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/ | Blog | High | Do not combine private data, untrusted content, and external communication in one agent context. |
| Prompt injection design patterns: https://arxiv.org/html/2506.08837v2 | Paper | High | Separate planning, authority, and execution paths; minimize untrusted context. |
| OpenAI introducing Codex: https://openai.com/index/introducing-codex/ | Blog | High | Parallel coding tasks need sandboxing, branches, and reviewable handoff artifacts. |

## YouTube and Practitioner Sources

| Source | Type | Authority | Relevant Neutral Lesson |
| --- | --- | --- | --- |
| Andrej Karpathy, "Software Is Changing (Again)": https://www.youtube.com/watch?v=LCEmiRjPEtQ | YouTube | Medium | Natural language is becoming a programming surface; prompts need engineering discipline. |
| Andrej Karpathy, "From Vibe Coding to Agentic Engineering": https://www.youtube.com/watch?v=96jN2OCOfLs | YouTube | Medium | Move from ad-hoc prompting to repeatable agentic engineering loops. |
| Simon Willison, "Engineering practices that make coding agents work": https://www.youtube.com/watch?v=owmJyKVu5f8 | YouTube | Medium | Experienced engineering judgment still matters: constrain agents and verify outputs. |
| Simon Willison, "Using LLMs for Python Development": https://www.youtube.com/watch?v=CH_AQJ2--FI | YouTube | Medium | Use LLMs as accelerators while keeping tests and developer understanding central. |
| Claude Code best practices at Code w/ Claude: https://www.youtube.com/watch?v=gv0WHhKelSE | YouTube | Medium | Agentic tools work better with repository setup, context hygiene, and iterative validation. |
| GitHub Copilot coding agent demo: https://www.youtube.com/watch?v=1GVBRhDI5No | YouTube | Medium | A useful agent workflow is issue to branch to PR to review, not direct production mutation. |
| Automatic code reviews with OpenAI Codex: https://www.youtube.com/watch?v=HwbSWVg5Ln4 | YouTube | Medium | AI review is valuable as an additional pass, not a replacement for ownership. |
| OpenAI Codex AGENTS.md tutorial: https://www.youtube.com/watch?v=NlNuoH5PPl4 | YouTube | Medium | Persistent agent instructions reduce repeated setup cost. |
| LangGraph human-in-the-loop tool control: https://www.youtube.com/watch?v=snI7BvB4Qxg | YouTube | Medium | Approval interrupts are a core safety pattern for sensitive actions. |
| GitHub Universe 2025 keynote: https://www.youtube.com/watch?v=P6Va0_KILi4 | YouTube | Medium | Agent workflows are moving toward issue, PR, and review-centered control planes. |
| Build, Share & Scale AI Coding Agents, GitHub Universe 2025: https://www.youtube.com/watch?v=5z0ISITteBQ | YouTube | Medium | Shared custom agents are useful when roles and adapters are separated from canonical rules. |

## Derived Principles

1. Use deterministic workflow before agent autonomy when the path is known.
2. Use multi-agent breadth for research and independent review, not for tightly
   coupled edits without a supervisor.
3. Keep agent guidance short, scoped, and example-driven.
4. Treat agent output as an untrusted patch until evidence proves otherwise.
5. Keep context just-in-time: references, search, summaries, and local artifacts
   beat bulk prompt loading.
6. Separate private data, untrusted content, and external communication.
7. Treat MCP and other tool interfaces as security boundaries, not convenience
   shortcuts.
8. Preserve progress artifacts for long-running work.

## GitHub API Snapshot

Collected on 2026-07-06 from the GitHub API:

| Query or Repo | Signal |
| --- | --- |
| `topic:mcp mcp` | 46,566 matching repositories |
| `topic:ai-agents ai` | 30,613 matching repositories |
| `topic:agentic-ai ai` | 9,462 matching repositories |
| `topic:rag rag` | 31,070 matching repositories |
| `topic:code-review ai` | 2,183 matching repositories |
| `modelcontextprotocol/servers` | 88,080 stars; recently pushed |
| `github/github-mcp-server` | 31,205 stars; MIT; official GitHub MCP server |
| `openai/codex` | 95,637 stars; Apache-2.0; terminal coding agent |
| `langchain-ai/langgraph` | 36,536 stars; MIT; resilient agents |
| `promptfoo/promptfoo` | 22,942 stars; MIT; prompt/agent/RAG testing |

These counts are trend signals, not quality proof. The playbook uses them only
to confirm that interoperability, agent orchestration, MCP, and evals are active
areas, not to justify adoption by popularity.
