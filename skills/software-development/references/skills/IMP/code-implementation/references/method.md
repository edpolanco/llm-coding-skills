# Code Implementation: method notes

Inputs: authorized task, design, repository baseline, acceptance criteria.

## Decision and evidence rules
- Read applicable instructions and relevant code/tests before editing. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Establish current diff and expected behavior. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Implement smallest coherent change with validation and error handling. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Add or update tests and docs without unrelated churn. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Run targeted checks and inspect actual diff for scope/security and failures. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Dirty unrelated user edits exist; preserve them and avoid broad formatting. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: file, change, requirement, test_command, result, diff_ref. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
