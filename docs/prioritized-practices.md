# Prioritized Practices

This priority list is tuned for embedded engineering, local automation,
intranet security, and limited token budgets.

## Scoring Criteria

1. Offline or intranet suitability.
2. Minimal security exposure.
3. Token efficiency.
4. Embedded/C/C++/firmware relevance.
5. Verification and traceability value.
6. Harness neutrality.
7. Automation potential.
8. Safety when the agent is wrong.

## P0: Pilot First

| Practice | Why It Matters | Neutral Rule |
| --- | --- | --- |
| Local-first context packs | Keeps sensitive code/logs inside the boundary and reduces token use. | Package only the files, logs, commands, constraints, and requirements needed for one task. |
| Read-before-edit | Prevents generic rewrites that break established firmware patterns. | Inspect nearby code, tests, docs, and build scripts before proposing changes. |
| Data classification | Prevents accidental leakage in public or cloud tools. | Mark inputs public, internal, sensitive, or export-blocked before using any AI. |
| Token-budget decomposition | Keeps long codebases workable. | Split work into explore, summarize, modify, verify. |
| Requirement-test-code trace rows | Supports audits, releases, and defect reviews. | Link requirement ID, code location, test case, and result. |
| AI output verification gate | Reduces risk of plausible but wrong changes. | Require build, static analysis, tests, simulation, log evidence, or human review. |

## P1: Pilot Next

| Practice | Why It Matters | Neutral Rule |
| --- | --- | --- |
| Hardware dependency declaration | Agents often miss MCU, board, timing, compiler, and peripheral constraints. | State target and runtime constraints in every relevant task. |
| Log debugging playbook | UART, TRACE32, CI, and crash logs are high-value local inputs. | Summarize symptom, first failure, repeated pattern, suspect module, and next experiment. |
| Self-healing knowledge loop | Prevents repeated rediscovery of the same defect or convention. | After resolving an issue, record cause, reproduction, fix, verification, and prevention. |
| Neutral task grammar | Makes prompts portable across tools. | Use role, goal, inputs, constraints, allowed actions, output format, verification. |
| Change risk classification | Firmware changes have uneven blast radius. | Classify low, medium, high risk and scale verification accordingly. |
| Repeatable build/test runner | Turns verification into a reusable local command. | Agents may run approved local commands and summarize evidence. |

## P2: Use Selectively After Pilot Evidence

| Practice | Why It Matters | Neutral Rule |
| --- | --- | --- |
| Offline reference index | Useful for datasheets and internal specs, but requires curation. | Maintain local searchable indexes for approved public/internal references. |
| Defect report normalization | Improves handoff and future retrieval. | Capture environment, symptom, reproduction, expected/actual result, logs, suspected change. |
| Code generation limit lines | Safety-critical code needs tighter control. | For ISR, boot, memory map, crypto, safety, and production config, prefer analysis or draft patches plus human review. |

## Exclude

- External SaaS analysis of sensitive source, logs, customer data, credentials,
  or internal defect reports.
- Product-specific prompt formats as the primary source of truth.
- Automatic commits, merges, deployments, or protected branch pushes by agents.
- Broad rewrites without staged review and rollback plans.
