# Test Strategy: method notes

Inputs: requirements, acceptance criteria, risk register, environment.

## Decision and evidence rules
- Map requirements and risks to appropriate test levels. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Select positive, negative, boundary and failure coverage. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Define environments, fixtures, oracles and test data safety. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Prioritize critical paths and specify entry/exit criteria. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Identify coverage gaps, owners and execution sequence. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Production-only test data is proposed; require safe synthetic alternative. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: requirement, risk, test_level, fixture, oracle, exit_criterion. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
