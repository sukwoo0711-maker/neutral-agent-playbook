# Adoption Checklist

Use this to pilot the playbook in a real project.

## Phase 0: Local Pilot

- [ ] Select one low-risk documentation or script task.
- [ ] Fill out `templates/task-brief.md`.
- [ ] Use `templates/implementation-notes.md`.
- [ ] Run the verification gate.
- [ ] Complete `templates/review-quiz.md`.
- [ ] Record time spent, token estimate, and review quality.

## Phase 1: Embedded Dry Run

- [ ] Select one requirement or defect with no proprietary public exposure.
- [ ] Fill hardware/runtime context.
- [ ] Add one trace row.
- [ ] Run build, static analysis, log review, or manual inspection.
- [ ] Record what the playbook missed.

## Phase 2: Tool Compatibility

- [ ] Try the same task brief with two different AI tools or one AI plus a human.
- [ ] Record differences in context loading, permissions, and output quality.
- [ ] Update `docs/compatibility-matrix.md`.

## Phase 3: Team Standard Candidate

- [ ] Run three successful pilots.
- [ ] Confirm public/private data policy with the organization.
- [ ] Decide which rules are mandatory.
- [ ] Add project-specific adapters outside this neutral repository.

## Metrics

| Metric | Before | After | Notes |
| --- | --- | --- | --- |
| Token estimate |  |  |  |
| Review time |  |  |  |
| Rework count |  |  |  |
| Verification commands run |  |  |  |
| Trace rows completed |  |  |  |
