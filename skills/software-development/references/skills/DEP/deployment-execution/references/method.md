# Deployment Execution: method notes

Inputs: approved release record, target identity, recovery plan, deployment tools.

## Decision and evidence rules
- Revalidate exact artifact digest, target, approval and preflight health. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Confirm stop criteria and recovery capability. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Execute only authorized release steps with observed command outcomes. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Check progressive rollout health and pause on unexpected state. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Verify deployed identity and smoke results, then hand off or invoke authorized recovery. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Command times out with unknown remote state; reconcile before retry. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: release_id, target, artifact_digest, step, actual_outcome, health, recovery_action. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
