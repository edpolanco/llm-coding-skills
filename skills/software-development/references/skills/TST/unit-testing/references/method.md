# Unit Testing: method notes

Inputs: unit contract, test cases, repository test framework.

## Decision and evidence rules
- Identify unit boundary and isolate external side effects. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Construct deterministic fixtures with meaningful assertions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Cover normal, boundary and error behavior. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Run selected native test command and inspect collected/passed/failed/skipped counts. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Verify tests detect relevant defect and report scope and limitations. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Runner collects zero tests; do not report pass. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: test_id, unit, fixture, assertion, command, outcome. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
