# Task Protocol

Use this protocol for any agent or human-assisted task.

## Before Work

1. Classify data.
2. Build a local context pack.
3. State the goal in one sentence.
4. List assumptions and unknowns.
5. Choose allowed actions.
6. Define verification.

## During Work

1. Read relevant files before editing.
2. Keep changes small.
3. Record decisions and deviations.
4. Ask before risky actions.
5. Prefer draft patches or reports for high-risk areas.

## After Work

1. Summarize changed behavior.
2. Attach evidence.
3. List unverified claims.
4. Update trace rows when applicable.
5. Run a review quiz for non-trivial changes.

## Multi-Agent Review Flow

```text
Scout -> gather sources and candidate practices
Picker -> rank by user context and constraints
Reviewer A -> argue for adoption
Reviewer B -> argue against adoption
Orchestrator -> decide adopt, defer, reject, or request more research
```

The review record should include role, input scope, findings, decision, evidence,
and residual risk. It should not include private reasoning traces.
