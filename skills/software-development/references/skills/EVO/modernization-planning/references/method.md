# Modernization Planning: method notes

Inputs: current architecture, impact report, constraints, candidate approaches.

## Decision and evidence rules
- Inventory legacy dependencies, support risks and critical behavior. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Compare retain, upgrade, replace and incremental migration options. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Define target state, compatibility strategy and transition slices. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Assess cost, migration/recovery risks and validation milestones. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Recommend roadmap with decision checkpoints and ownership. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Big-bang rewrite lacks migration and rollback evidence; reject readiness. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: option, target_state, transition_slice, compatibility, risk, milestone, owner. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
