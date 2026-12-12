# Tst Stage Coordination: method notes

Inputs: authorized increment, stage inputs, current risk profile and gate evidence.

## Decision and evidence rules
- Inspect stage S06 contract in SDLC-001 and identify missing or stale inputs. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Select relevant activities from SK-TST-001 test-strategy, SK-TST-002 test-case-design, SK-TST-003 unit-testing, SK-TST-004 integration-testing, SK-TST-005 end-to-end-testing, SK-TST-006 regression-testing, SK-TST-007 performance-testing, SK-TST-008 security-testing, SK-TST-009 static-analysis, SK-TST-010 acceptance-testing, SK-TST-011 defect-triage; document inclusion and exclusion reasons. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Resolve required dependencies in catalog order; validate handoffs, coordinate overlapping writes and stop dependent work on blockers. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Collect actual outputs and map evidence to each stage gate criterion; revisit earlier stages when evidence changes. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Use SK-FND-009 to evaluate G06; keep waiver distinct from pass and identify next authorized action. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
A mandatory gate criterion lacks evidence; do not advance dependent work. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: activity_id, selection_reason, dependency_status, output_ref, gate_criterion, evidence, gate_disposition, next_action. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
