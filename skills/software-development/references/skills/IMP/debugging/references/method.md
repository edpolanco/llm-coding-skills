# Debugging: method notes

Inputs: defect report, reproduction, baseline and tools.

## Decision and evidence rules
- Record expected versus actual behavior and minimal reproduction. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Gather logs and isolate variables with hypotheses. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Test one discriminating hypothesis at a time and record outcomes. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Fix confirmed cause within scope, not just symptom. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Reproduce before and verify after with regression test. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Intermittent failure cannot be reproduced; report evidence limits rather than declare fixed. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: reproduction, hypothesis, experiment, observed_result, root_cause, fix, test. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
