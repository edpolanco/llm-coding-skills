# Refactoring: method notes

Inputs: code scope, behavior contract, baseline tests.

## Decision and evidence rules
- Establish current behavior and characterization tests. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Identify structural issue and bounded target transformation. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Make incremental behavior-preserving edits. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Run relevant checks after each meaningful step. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Compare public interfaces and behavior, inspect diff and report residual risk. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Existing failing tests obscure preservation; record baseline and avoid unsupported success. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: target, structural_issue, transformation, baseline_test, after_test, behavior_delta. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
