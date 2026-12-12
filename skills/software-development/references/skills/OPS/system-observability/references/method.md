# System Observability: method notes

Inputs: architecture, service objectives, data sensitivity, telemetry stack.

## Decision and evidence rules
- Identify critical user journeys and failure modes. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Define meaningful metrics, structured logs and trace correlation. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Specify labels, sampling, retention and redaction to control cardinality and privacy. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Configure instrumentation/dashboard only within authorized scope. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Verify emitted signals with known synthetic events and link runbook actions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Proposed logs contain authentication tokens; redact and reject unsafe logging. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: signal, metric, label, retention, redaction, synthetic_event, runbook. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
