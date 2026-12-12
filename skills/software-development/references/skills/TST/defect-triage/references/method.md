# Defect Triage: method notes

Inputs: defect reports, impact evidence, risk criteria.

## Decision and evidence rules
- Deduplicate reports while preserving evidence. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Confirm reproduction status and affected versions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Classify severity by consequence and priority by urgency/constraints. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Assign owner, workaround and next action. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Track resolution and require retest evidence before closure. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Unreproduced high-impact report remains open with investigation owner. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: defect_id, affected_version, reproduction, severity, priority, owner, disposition. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
