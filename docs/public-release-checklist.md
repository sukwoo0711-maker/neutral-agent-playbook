# Public Release Checklist

Use this before pushing, tagging, or announcing the repository.

## Repository Isolation

- [ ] This directory is its own Git repository.
- [ ] `git status --short` shows only intended files.
- [ ] `.gitignore` excludes local state, secrets, caches, exports, and private
      material.
- [ ] No parent workspace files are staged.

## Public-Safety Scan

- [ ] `python scripts/validate_repo.py` passes.
- [ ] No tokens, keys, passwords, private certs, cookies, or `.env` files.
- [ ] No private hostnames, VPN routes, customer names, incident IDs, or raw
      internal logs.
- [ ] Examples use generic placeholders.

## Document Quality

- [ ] Markdown links were reviewed or checked.
- [ ] JSON files parse.
- [ ] `docs/ai/rules.yaml` matches the expected rule shape.
- [ ] Evidence index separates official sources from trend signals.

## Review Completion

- [ ] Scout result recorded.
- [ ] Picker result recorded.
- [ ] Positive review recorded.
- [ ] Negative review recorded.
- [ ] Orchestrator decision recorded.

## Release Decision

- [ ] State whether this is a pilot, stable team standard, or research draft.
- [ ] List known gaps.
- [ ] List the next validation step.
