# Multi-Agent Review

This repository was produced with a role-based review flow. The roles are
neutral and can be run by any AI or human reviewer.

## Roles

| Role | Purpose | Status |
| --- | --- | --- |
| Scout | Gather as many GitHub, YouTube, docs, and practice sources as possible. | Complete |
| Picker | Prioritize sources and practices for embedded, automation, intranet security, and limited-token use. | Complete |
| Reviewer A | Argue for adoption and explain upside. | Complete |
| Reviewer B | Argue against adoption and explain risks. | Complete |
| Orchestrator | Compare both sides and decide final recommendations or request more research. | Complete |

## Picker Result

Selection criteria:

1. Offline or intranet suitability.
2. Minimal security exposure.
3. Token efficiency.
4. Embedded/C/C++/firmware relevance.
5. Verification and traceability value.
6. Harness neutrality.
7. Automation potential.
8. Safety when the agent is wrong.

Top recommendations:

| Priority | Item | Decision |
| --- | --- | --- |
| P0 | Local-first context packs | Pilot now |
| P0 | Read-before-edit rule | Pilot now |
| P0 | Data classification | Pilot now |
| P0 | Token-budget decomposition | Pilot now |
| P0 | Requirement-test-code traceability | Pilot now |
| P0 | AI output verification gate | Pilot now |
| P1 | Hardware/runtime declaration | Pilot now |
| P1 | Log debugging playbook | Pilot now |
| P1 | Self-healing knowledge loop | Pilot now |
| P1 | Neutral task grammar | Pilot now |
| P1 | Change risk classification | Pilot now |
| P1 | Repeatable local build/test runner | Pilot now |
| P2 | Offline reference index | Hold until document ownership and security policy are defined |
| P2 | Defect report normalization | Pilot selectively |
| P2 | Code generation limit lines | Use for high-risk firmware areas |

## Scout Result

The Scout reviewed 48 candidate sources across GitHub, official docs, blogs,
papers, and YouTube. The strongest signals were:

1. GitHub's WRAP pattern: write effective issues, refine instructions, use
   atomic tasks, and pair with the agent.
2. OpenAI and AGENTS.md guidance: persistent repository instructions reduce
   repeated setup cost when kept portable and layered.
3. Anthropic agent harness guidance: long-running work needs progress artifacts,
   just-in-time context, and evaluator roles.
4. MCP guidance: tool access is a security boundary requiring least privilege,
   consent, auth, and audit logs.
5. Simon Willison's security warning: avoid combining private data, untrusted
   content, and external communication in one agent.
6. Karpathy's agentic engineering framing: move from ad-hoc vibe coding to
   spec, test, review, and repeatable engineering loops.

Additional rules added from the Scout:

- prefer deterministic workflows when the steps are known
- use multi-agent breadth for research and independent review
- keep tool access task-scoped and least-privilege
- treat agent output as an untrusted patch until verified
- use progress artifacts for long-running work
- use just-in-time context instead of dumping large files into prompts

## Positive Review

Reviewer A verdict: adopt.

Key reasons:

- The repository matches embedded, intranet, limited-token, local-first, and
  traceability needs instead of generic AI productivity advice.
- Canonical guidance lives under `docs/ai/`, while `AGENTS.md` is only a thin
  compatibility layer.
- Templates cover request, implementation, and review stages.
- Risk-based verification and data classification are practical for internal
  engineering environments.
- The evidence index translates product-specific guidance into neutral lessons.

Reviewer A requested these improvements:

- fill the pending negative and orchestrator review sections
- add a completed task example
- add local validation or CI for JSON/YAML and public-safety checks
- add sanitization examples
- add an adoption checklist

## Negative Review

Reviewer B verdict: defer until operational safeguards are added.

Key risks:

- The directory must become an independent Git repository before public push.
- The review record must be completed before final recommendation.
- Security policy needs local validation, not only declarations.
- Topic/star trend signals should remain secondary evidence.
- Tool neutrality does not prove identical behavior across AI tools.
- The read order may be too large for limited-token use.
- Embedded validation needs concrete build/log/trace examples.
- `practice.schema.json` needs matching practice data.

Reviewer B requested these gates:

- independent repo, `.gitignore`, release checklist, and secret/history scan
- JSON/YAML validation and Markdown checks
- compatibility matrix
- traceability dry run
- tool-independent local workflow

## Orchestrator Decision

Final verdict: publish-as-pilot.

Rationale:

- Reviewer A is correct that the playbook fits embedded, automation, intranet,
  limited-token, local-first, and traceability needs.
- Reviewer B is correct that this should not be presented as a stable team
  standard before real project pilots.
- The main blocking issues from Reviewer B were reduced before publication:
  the directory is now an independent Git repository, local validation exists,
  public release checks exist, compatibility limits are documented, and a
  sanitized embedded dry run example was added.
- The repository is public-safe as a pilot because it contains neutral guidance,
  generic examples, local validation, and no private project artifacts.

Required before stable adoption:

1. Run at least three project pilots.
2. Record token estimates, review time, rework count, and verification quality.
3. Validate the same task brief with at least two AI tools or one AI plus a
   human reviewer.
4. Confirm data classification terms with the user's organization.
5. Add project-specific adapters outside this neutral repository.

Public push decision:

- Approved as a public pilot repository.
- Not approved as a final team standard yet.
- Next work should focus on pilot evidence, compatibility observations, and
  stronger traceability dry runs.
