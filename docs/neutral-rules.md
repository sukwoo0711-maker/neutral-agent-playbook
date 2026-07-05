# Neutral Rules

These rules are written for humans and AI agents. They avoid vendor-specific
syntax and can be read as ordinary Markdown.

## Rule Format

Each rule uses this shape:

```text
rule: <short name>
intent: <why this rule exists>
must: <required behavior>
must_not: <forbidden behavior>
verify: <how to prove it was followed>
```

## Universal Rules

### 1. Start With Unknowns

intent: Find cheap failures before implementation.

must:
- List known unknowns and likely unknown unknowns before changing files.
- Identify decisions that could change architecture, security, or test scope.

must_not:
- Treat an unclear request as permission to invent policy.

verify:
- The task notes include assumptions and open questions.

### 2. Read Before Editing

intent: Protect existing architecture and local conventions.

must:
- Read nearby code, tests, docs, and build commands before edits.
- Summarize the local pattern you are following.

must_not:
- Replace established project patterns with generic best practices without a
  reason tied to the codebase.

verify:
- The implementation notes cite the files or commands inspected.

### 3. Use Small Tasks

intent: Keep work reviewable under limited token and review budgets.

must:
- Split large goals into atomic tasks with independent verification.
- Keep each task small enough for a focused diff or report.

must_not:
- Ask an agent to rewrite broad systems without intermediate review gates.

verify:
- Each task has one primary goal and one verification path.

### 4. Classify Data Before Sharing

intent: Prevent accidental leakage of internal or sensitive information.

must:
- Classify inputs as public, internal, sensitive, or export-blocked.
- Use local/offline execution for sensitive and export-blocked inputs.

must_not:
- Paste private source, logs, credentials, customer data, or defect records into
  an external service without explicit approval.

verify:
- The task brief declares the data class and allowed execution location.

### 5. Declare Hardware and Runtime Constraints

intent: Embedded work fails when target details are implicit.

must:
- State MCU, board, compiler, RTOS/bare-metal mode, memory limits, timing
  constraints, buses, peripherals, and debug tools when relevant.

must_not:
- Assume desktop behavior applies to firmware, ISR, boot, memory-mapped IO, or
  safety-critical code.

verify:
- The task brief includes a hardware/runtime section or says "not applicable."

### 6. Require Evidence

intent: Separate plausible output from verified work.

must:
- Attach evidence for claims: commands run, logs, screenshots, tests, review
  findings, or source references.

must_not:
- Mark work complete because the plan sounds reasonable.

verify:
- The final report contains verification evidence or an explicit gap.

### 7. Keep Human Control Over Risky Actions

intent: Preserve safety and accountability.

must:
- Ask before destructive operations, public publishing, credential changes,
  scheduler/config changes, or production-affecting actions.
- Prefer draft changes and review queues over automatic mutation.

must_not:
- Let an agent approve, merge, deploy, delete, rotate secrets, or modify
  protected branches on its own.

verify:
- Risky actions have an approval record or are absent.

### 8. Trace Requirement to Test

intent: Make engineering work auditable.

must:
- Link each meaningful change to requirement, code location, test, and result
  when the project requires traceability.

must_not:
- Leave generated code without a reason, owner, or validation path.

verify:
- A trace row exists for requirement, code, test, and result.

### 9. Record Deviations

intent: Preserve learning across sessions.

must:
- Note when implementation diverges from the original plan and why.
- Record conservative choices and unresolved risks.

must_not:
- Hide failed attempts that affect the final design.

verify:
- Implementation notes include a deviations section.

### 10. Review Against Both Sides

intent: Avoid one-sided adoption of fashionable tools.

must:
- Capture a positive case and a negative case before adopting new workflow
  rules, automation, or agent access.

must_not:
- Adopt tools only because they are popular or new.

verify:
- The decision record includes pro, con, and final judgment.
