# Release Planning: method notes

Inputs: verified artifact, test/gate evidence, target, release policy.

## Decision and evidence rules
- Identify immutable release version and intended environment. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Review required pre-release gates, deviations and approval provenance. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Check compatibility, migration, communications and operational ownership. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Link recovery plan and stop criteria. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Produce ready/not-ready decision separate from actual deployment. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Mandatory quality gate failed; release not ready. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: release_id, digest, target, gate, approval, recovery_ref, readiness. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
