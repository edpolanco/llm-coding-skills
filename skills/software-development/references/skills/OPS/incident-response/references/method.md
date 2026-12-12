# Incident Response: method notes

Inputs: incident signal, runbook, authority, service context.

## Decision and evidence rules
- Confirm affected scope and severity using current evidence. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Establish incident owner, communication route and event timeline. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Choose reversible authorized containment and preserve diagnostics. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Reconcile service state and coordinate recovery against objectives. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Verify restoration and assign follow-up without inventing root cause. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Production mitigation exceeds delegated authority; escalate and preserve evidence. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: incident_id, severity, timestamp, action, owner, service_state, follow_up. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
