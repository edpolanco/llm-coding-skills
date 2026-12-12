# Task Decomposition: method notes

Inputs: scoped increment, requirements, design, repository map.

## Decision and evidence rules
- Identify independently verifiable slices and their boundaries. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Map tasks to requirements, files/interfaces and dependencies. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Define expected edits and acceptance checks for each task. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Order prerequisites and identify parallel conflicts. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Record estimates, blockers and integration checkpoints. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Two tasks mutate same schema concurrently; serialize or coordinate. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: task_id, requirement, affected_area, depends_on, acceptance, blocker. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
