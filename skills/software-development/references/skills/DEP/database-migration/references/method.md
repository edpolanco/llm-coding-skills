# Database Migration: method notes

Inputs: schema baseline, target schema, data volume, authority, recovery constraints.

## Decision and evidence rules
- Identify exact database and current schema/version. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Design ordered compatible changes and idempotent backfill. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Assess lock duration, data integrity and rollback or forward-recovery feasibility. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Rehearse on representative disposable data and verify row counts/constraints. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Obtain approval and recovery evidence before any live mutation. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Verify applied version and data only if execution explicitly authorized. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Destructive migration has no tested recovery; block live execution. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: database, source_schema, target_schema, step, lock_risk, backfill, validation, recovery. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
