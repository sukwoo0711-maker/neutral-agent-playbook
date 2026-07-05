# Security Boundaries

This public repository must remain safe to share.

## Data Classes

| Class | Examples | Allowed Use |
| --- | --- | --- |
| Public | public docs, public repo links, sanitized examples | any approved tool |
| Internal | internal conventions, non-sensitive architecture summaries | local or approved intranet tools |
| Sensitive | source code, defect records, logs, unreleased designs | local/offline or explicitly approved environment |
| Export-blocked | credentials, customer data, regulated data, private keys | never send to external AI or public repo |

## External Side Effects

Agents must ask before:

- public publishing
- email, chat, issue, PR, or social posting
- repository creation or deletion
- secret, scheduler, CI, deployment, or permission changes
- destructive file operations
- production-affecting commands

## Lethal Trifecta Rule

Do not give one agent all three at the same time:

1. private or sensitive data
2. untrusted external content
3. permission to communicate externally

If a task requires all three, split it into separate roles with human approval
between them. For example, one role summarizes untrusted content, another role
reviews private data locally, and a human controls any external message.

## Tool Boundary Rule

Tool access is a security boundary. Prefer:

- read-only before read/write
- allowlisted commands before shell freedom
- local tools before external services for sensitive data
- per-task credentials before broad tokens
- audit logs for every external action

## Public Repo Hygiene

Do not commit:

- API keys, tokens, passwords, private certs, cookies, SSH material
- internal hostnames, VPN routes, customer names, incident IDs
- raw firmware logs from private projects
- proprietary source code
- confidential requirements or test results

Use sanitized examples and generic names.
