# Deployment Verification: method notes

Inputs: deployment record, expected artifact, smoke scenarios, telemetry.

## Decision and evidence rules
- Confirm target environment and actual running artifact identity. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Execute scoped smoke checks on critical flows with safe fixtures. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Compare health/error metrics to baseline and thresholds. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Check migrations, dependency readiness and operational ownership as applicable. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Report observed readiness, failures and recovery trigger evidence. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Pipeline green but running version is old; report failure. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: target, expected_digest, observed_digest, smoke_check, health_metric, threshold, handoff. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
