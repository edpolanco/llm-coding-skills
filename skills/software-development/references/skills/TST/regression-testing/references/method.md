# Regression Testing: method notes

Inputs: change diff, trace links, prior tests, baseline.

## Decision and evidence rules
- Identify affected behavior and transitive dependencies. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Select tests based on change impact and critical journeys. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Compare baseline failures where evidence exists. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Execute selected tests and inspect counts, outcomes and skips. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Classify new versus preexisting failures and justify untested areas. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Only unrelated tests pass; cannot establish regression safety. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: change, affected_behavior, test_selection, baseline_result, current_result, gap. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
