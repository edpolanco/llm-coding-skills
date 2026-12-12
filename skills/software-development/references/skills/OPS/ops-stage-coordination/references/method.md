# Ops Stage Coordination: method notes

Inputs: authorized increment, stage inputs, current risk profile and gate evidence.

## Decision and evidence rules
- Inspect stage S08 contract in SDLC-001 and identify missing or stale inputs. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Select relevant activities from SK-OPS-001 system-observability, SK-OPS-002 health-monitoring, SK-OPS-003 incident-response, SK-OPS-004 root-cause-analysis, SK-OPS-005 vulnerability-management, SK-OPS-006 backup-and-recovery, SK-OPS-007 performance-optimization, SK-OPS-008 operational-maintenance; document inclusion and exclusion reasons. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Resolve required dependencies in catalog order; validate handoffs, coordinate overlapping writes and stop dependent work on blockers. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Collect actual outputs and map evidence to each stage gate criterion; revisit earlier stages when evidence changes. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Use SK-FND-009 to evaluate G08; keep waiver distinct from pass and identify next authorized action. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
A mandatory gate criterion lacks evidence; do not advance dependent work. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: activity_id, selection_reason, dependency_status, output_ref, gate_criterion, evidence, gate_disposition, next_action. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
