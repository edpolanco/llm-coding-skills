# Backup And Recovery: method notes

Inputs: backup policy, data inventory, recovery objectives, authorized isolated target.

## Decision and evidence rules
- Inventory backup sets, scope, age, retention and encryption. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Check integrity and access without exposing sensitive contents. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Restore selected backup into isolated authorized target. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Verify data consistency, application usability and actual recovery time. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Compare recovery point/time to objectives and document gaps. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Backup exists but restore cannot run; recoverability remains unverified. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: backup_id, scope, created_at, integrity, restore_target, restore_result, rpo, rto. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
