# Dependency Management: method notes

Inputs: dependency manifests, lockfile, compatibility and security requirements.

## Decision and evidence rules
- Inventory direct and transitive dependencies and current versions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Identify reason for update and compatible candidate versions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Check primary release notes, license and known vulnerability sources. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Update only authorized dependencies using native resolver and review lockfile diff. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Run build/tests and record rollback path and unresolved findings. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Resolver unexpectedly upgrades unrelated major dependencies; stop and narrow change. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: package, old_version, new_version, reason, license, lockfile_diff, test. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
