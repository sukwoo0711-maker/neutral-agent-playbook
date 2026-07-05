# Embedded Dry Run Example

This is a public-safe example showing how the playbook can be applied without
revealing internal firmware or logs.

## Task Brief Summary

```text
role: firmware log reviewer
goal: identify the likely cause of a recurring UART timeout in a sanitized log
data_class: public sanitized example
allowed_execution: local or public AI
allowed_actions: read, analyze, recommend next experiment
forbidden_actions: edit production code, infer private register behavior
verification: cite log lines and propose one target-side measurement
```

## Hardware Context

```text
mcu: <MCU_FAMILY>
board_revision: <BOARD_REV>
compiler: <COMPILER_VERSION>
runtime: bare-metal
peripheral: UART
debug_tools: serial log, optional hardware trace
timing_constraint: RX callback must drain buffer before next frame
```

## Sanitized Log

```text
00:00.000 boot: firmware=<VERSION> board=<BOARD_REV>
00:01.120 uart0: rx_start len=64
00:01.125 uart0: rx_timeout pending=64 isr_count=0
00:01.126 diag: irq_masked section=critical duration_us=780
00:01.130 uart0: recover reset_fifo=1
```

## Analysis Output

Likely cause:

- The timeout coincides with a long critical section and no UART ISR count.
- The first experiment should measure interrupt masking duration around the
  critical section and compare it with the UART frame timing budget.

Do not conclude:

- Do not claim a specific register defect without datasheet or code evidence.
- Do not propose production code changes before measuring the timing budget.

## Trace Row

| Requirement | Code | Test | Result | Owner |
| --- | --- | --- | --- | --- |
| REQ-UART-001: receive frames without timeout under nominal load | `<driver_uart.c>` | Measure interrupt mask duration and UART timeout rate | Pending target validation | Firmware owner |
