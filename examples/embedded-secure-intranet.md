# Embedded Secure Intranet Profile

Use this profile when the project involves firmware, hardware logs, internal
specifications, or restricted networks.

## Default Policy

```text
data_class: internal
allowed_execution: local workstation or approved intranet host
external_ai: public docs and sanitized examples only
default_action: read/report/draft patch
destructive_action: ask first
public_publish: sanitized docs only
```

## Required Task Context

- MCU or SoC:
- Board revision:
- Compiler and version:
- Build command:
- RTOS or bare-metal:
- Debug tools:
- Relevant buses/peripherals:
- Timing constraints:
- Memory constraints:
- Safety/security classification:

## Firmware Risk Levels

| Risk | Examples | Minimum Verification |
| --- | --- | --- |
| Low | comments, docs, test names, non-runtime scripts | review or lint |
| Medium | drivers, parsers, build scripts, diagnostic tools | build plus focused test |
| High | ISR, boot, memory map, clocks, watchdog, safety, crypto, production config | human review plus target-specific validation |

## Local Context Pack

```text
role: firmware reviewer
goal: analyze one issue or draft one patch
inputs:
  - requirement ID or defect ID
  - exact source files
  - relevant headers
  - build command
  - failing log excerpt
  - hardware profile
constraints:
  - do not invent register behavior
  - cite datasheet or code evidence
  - keep patch minimal
allowed_actions:
  - read
  - draft patch
  - run approved local build/test commands
output_format:
  - summary
  - assumptions
  - patch or findings
  - verification
  - unresolved risks
```

## Export Rules

- Public AI may receive public datasheet excerpts, public API docs, and
  sanitized pseudocode.
- Internal source, internal logs, credentials, unreleased designs, customer
  data, and defect databases stay local unless explicitly approved.
- Generated summaries must be reviewed before leaving the intranet.

## Trace Row

| Requirement | Code | Test | Result | Owner |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |
