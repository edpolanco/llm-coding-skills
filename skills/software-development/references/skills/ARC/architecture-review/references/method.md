# Architecture Review: method notes

Inputs: architecture version, requirements, decision records, evidence.

## Decision and evidence rules
- Map material requirements to architecture elements. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Inspect boundaries, dependencies, data ownership and failure modes. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Challenge capacity, security, recovery and cost assumptions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Record findings with severity, evidence and suggested remediation. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Reassess changed artifacts and distinguish review completion from design approval. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
A critical trust boundary is omitted; report finding and block gate recommendation. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: finding_id, requirement, location, severity, evidence, remediation. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
