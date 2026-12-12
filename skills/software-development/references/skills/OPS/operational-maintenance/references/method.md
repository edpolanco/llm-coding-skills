# Operational Maintenance: method notes

Inputs: asset inventory, maintenance policy, risk and configuration baselines.

## Decision and evidence rules
- Inventory affected versions, support status and maintenance windows. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Classify required patches and operational dependencies. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Plan compatible change, backups and recovery checks. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Execute only authorized maintenance or route implementation through relevant stages. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Verify health and updated inventory, record deferred items. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Patch requires downtime outside approved window; defer and escalate. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: asset, old_version, target_version, window, risk, recovery, verification. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
