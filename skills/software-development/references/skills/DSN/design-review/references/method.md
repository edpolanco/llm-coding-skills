# Design Review: method notes

Inputs: design version, requirements, contracts and evidence.

## Decision and evidence rules
- Check requirements coverage and interface consistency. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Walk normal, boundary and failure sequences. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Check implementability, migration, accessibility and security as relevant. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Derive missing tests and findings with evidence. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Recheck revisions and distinguish review success from accepted design. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Contract disagrees with database nullability; report mismatch. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: finding_id, design_location, scenario, severity, evidence, owner. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
