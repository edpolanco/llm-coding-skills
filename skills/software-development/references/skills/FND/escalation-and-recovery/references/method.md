# Escalation And Recovery: method notes

Inputs: failure record, attempted actions, last known safe state.

## Decision and evidence rules
- Classify missing authority, transient fault, permanent fault or unsafe state. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Preserve diagnostic evidence and identify affected dependent tasks. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Compare recovery options against known safe state and authorized rollback boundary. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Retry only with changed conditions and at most two attempts. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Escalate with owner, exact blocker, evidence and requested decision. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
A deployment timeout has unknown remote state; reconcile state before retrying. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: failure_class, attempt_history, recovery_options, stop_condition, owner. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
