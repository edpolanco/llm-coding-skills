# Change Impact Analysis: method notes

Inputs: proposed change, artifact graph, baseline, risk criteria.

## Decision and evidence rules
- Identify changed requirements, interfaces, data and dependencies. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Traverse upstream/downstream trace links and actual consumers. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Assess compatibility, security, migration and operational impact. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Identify affected tests, approvals and stale evidence. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Recommend affected stages and scoped revalidation plan. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Unknown external consumers make breaking-change impact unresolved. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: change, affected_artifact, dependency_path, impact, invalidated_evidence, revalidation. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
