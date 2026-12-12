# Codebase Discovery: method notes

Inputs: repository root, authorized targets, task context.

## Decision and evidence rules
- Identify repository root, revision, dirty state and applicable local instructions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Map entry points, package manifests, build and test commands from actual files. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Follow task-relevant call paths, data flows and dependency boundaries. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Inspect representative tests and configuration without exposing secrets. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Record file/symbol locations and distinguish inferred behavior from executed behavior. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
A nested project contains different instructions; respect applicable scope. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: path, symbol, responsibility, dependency, test_command, evidence. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
