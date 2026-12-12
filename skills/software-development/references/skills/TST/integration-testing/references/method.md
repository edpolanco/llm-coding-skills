# Integration Testing: method notes

Inputs: component contracts, test cases, isolated dependencies.

## Decision and evidence rules
- Identify real interaction boundary and compatible dependency versions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Provision authorized disposable fixtures and seed synthetic data. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Exercise serialization, transactions, timeouts and error propagation. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Run tests and capture actual outcomes and dependency identities. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Clean up fixtures and report simulated versus real boundaries. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Mock-only test cannot establish real database transaction behavior. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: interface, dependency_version, fixture, scenario, outcome, cleanup. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
