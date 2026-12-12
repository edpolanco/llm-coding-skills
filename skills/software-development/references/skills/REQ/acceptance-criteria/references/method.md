# Acceptance Criteria: method notes

Inputs: requirements baseline, business rules, test constraints.

## Decision and evidence rules
- For each requirement identify observable success and failure outcomes. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Write concrete given/when/then scenarios with values and boundaries. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Include invalid input, permissions and relevant error cases. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Define deterministic oracle and permitted tolerances. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Trace scenarios to requirement IDs and review omissions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Requirement says fast without a threshold; flag rather than invent one. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: scenario_id, requirement_id, given, when, then, oracle. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
