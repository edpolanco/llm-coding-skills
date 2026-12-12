# Software Architecture: method notes

Inputs: requirements, risk register, existing architecture.

## Decision and evidence rules
- Identify system context, actors, external systems and trust boundaries. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Allocate responsibilities to components and define interactions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Compare viable patterns against quality attributes and constraints. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Specify failure isolation, data ownership and deployment boundaries. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Trace decisions to requirements and identify experiments for risky assumptions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
A proposed shared database breaks tenant isolation; revise or flag. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: component, boundary, interaction, requirement, tradeoff, validation. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
