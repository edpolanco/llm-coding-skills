# Test Case Design: method notes

Inputs: requirement or behavior contract, risk and trace links.

## Decision and evidence rules
- Derive equivalence classes and boundaries from input domain. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Specify preconditions, data, steps and exact oracle. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Include negative, permission, failure and recovery scenarios as applicable. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Assign stable test IDs and map to requirements. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Review independence, determinism and fixture cleanup. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Ambiguous expected rounding rule prevents deterministic oracle. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: test_id, requirement, precondition, input, steps, expected, cleanup. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
