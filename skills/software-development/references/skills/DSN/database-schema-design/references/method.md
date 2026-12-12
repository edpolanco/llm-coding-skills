# Database Schema Design: method notes

Inputs: component design, entities, access patterns, migration constraints.

## Decision and evidence rules
- Define entities, keys, relationships, nullability and constraints. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Check normalization and intentional denormalization trade-offs. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Map indexes to actual query patterns and uniqueness needs. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Plan migration ordering, backfill, locking and compatibility. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Verify representative queries and integrity cases in disposable environment when required. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Adding non-null column to populated table without backfill is unsafe. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: entity, column, key, constraint, index, query, migration_step. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
