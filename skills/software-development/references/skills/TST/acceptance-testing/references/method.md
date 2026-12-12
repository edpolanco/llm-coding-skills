# Acceptance Testing: method notes

Inputs: approved acceptance criteria, artifact, test cases, environment.

## Decision and evidence rules
- Confirm criterion version and artifact identity. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Map each criterion to observable scenario and oracle. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Execute authorized scenarios and collect actual outcomes. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Record pass/fail/not-run per criterion with evidence. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Identify required stakeholder approval separately from technical results. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
One mandatory scenario unavailable; acceptance cannot pass. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: criterion_id, scenario, artifact, expected, actual, disposition, approval. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
