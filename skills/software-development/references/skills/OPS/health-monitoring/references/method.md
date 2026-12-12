# Health Monitoring: method notes

Inputs: service identity, objectives, telemetry access, review window.

## Decision and evidence rules
- Confirm service/environment and freshness of telemetry. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Compare availability, latency, errors and saturation to agreed objectives. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Distinguish missing signals from healthy observations. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Identify anomalies, affected scope and escalation triggers. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Record point-in-time findings and owner without claiming ongoing monitoring. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Metrics are stale after collector outage; health unknown. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: service, window, signal, objective, observed, freshness, disposition. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
