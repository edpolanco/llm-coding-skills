# Sdlc Orchestration: method notes

Inputs: authorized objective, context, risk profile, catalog, existing stage records.

## Decision and evidence rules
- Identify increment boundary, current lifecycle entry point and authority; select T1/T2/T3 from impact. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Resolve available skill versions and mandatory dependency graph; distinguish package availability from execution applicability. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Select stage coordinators and smallest sufficient specialized activities; record why omitted stages are not applicable. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Maintain versioned artifact and evidence ledger; schedule dependency-ready activities and serialize overlapping changes. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Route failed checks and changed requirements to responsible stage; invalidate affected downstream evidence and approvals. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Require applicable quality gates and explicit authority before release or destructive work; report partial progress and next action without claiming inaccessible execution. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
A requested production release lacks current approval; stop release while permitting independent safe work. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: increment_id, profile, selected_stage, skill_id, dependency_state, artifact_ref, gate_status, invalidated_evidence, next_action. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
