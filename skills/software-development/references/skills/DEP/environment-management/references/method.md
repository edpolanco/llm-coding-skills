# Environment Management: method notes

Inputs: environment inventory, configuration baseline, access constraints.

## Decision and evidence rules
- Identify target account, namespace, deployment and ownership. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Compare required config keys and dependency versions without revealing values. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Check isolation, permissions, network routes and secret references. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Verify drift and environment-specific assumptions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Report readiness and approved remediation without copying production secrets. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Target credentials resolve to production instead of staging; block. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: environment, identity, config_key, expected, observed, drift, owner. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
