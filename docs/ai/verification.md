# Verification

Verification must match risk. A small documentation change may need only review;
a firmware runtime change may need build, tests, target validation, and human
approval.

## Evidence Types

- command output
- build or test result
- static analysis result
- rendered document or screenshot
- traceability row
- review finding
- manual inspection note
- explicit "not verified" statement with reason

## Verification Checklist

- [ ] Data class declared.
- [ ] Relevant files or references inspected.
- [ ] Assumptions listed.
- [ ] Risk level assigned.
- [ ] Mechanical verification run, or reason recorded.
- [ ] Human review required for high-risk actions.
- [ ] Residual risks listed.
- [ ] Follow-up work tracked.

## Risk-Based Gate

| Risk | Minimum Gate |
| --- | --- |
| Low | review or formatting check |
| Medium | build, test, lint, schema validation, or focused manual review |
| High | mechanical verification plus independent human review |
| Critical | project owner approval plus domain-specific validation |

## Completion Rule

Do not mark work complete unless the evidence proves the requested outcome.
If evidence is weak, indirect, missing, or narrower than the claim, continue
working or report the gap.
