# Rollback Planning: method notes

Inputs: release plan, previous artifact, data compatibility, recovery objectives.

## Decision and evidence rules
- Identify failure signals and measurable rollback triggers. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Determine last known good version and state dependencies. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Assess schema/data compatibility and choose rollback or forward recovery. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Specify authorized steps, owners, time budget and verification. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Rehearse safely and document irreversible risks and approval needs. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Schema change makes old application incompatible; design forward recovery. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: trigger, known_good_version, step, data_compatibility, verification, owner, recovery_time. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
