# End To End Testing: method notes

Inputs: user journeys, deployed test environment, acceptance scenarios.

## Decision and evidence rules
- Verify environment and target artifact identity. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Establish synthetic accounts and isolated state. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Execute complete user workflows through public interfaces. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Assert user-visible and permitted persisted outcomes, including failures. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Capture results, flakiness and cleanup without exposing credentials. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Test points to production with no permission; block execution. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: journey, artifact_version, environment, step, assertion, result. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
