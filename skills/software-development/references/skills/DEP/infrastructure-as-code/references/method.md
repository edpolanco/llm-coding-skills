# Infrastructure As Code: method notes

Inputs: desired infrastructure, current state, authority, environment.

## Decision and evidence rules
- Identify account, workspace, state ownership and provider versions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Define declarative resources with least privilege and environment isolation. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Validate syntax and generate plan against authorized state. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Inspect creates, updates, replacements and deletes with cost and impact. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Require approval for apply and verify actual state only if authorized. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Plan replaces production database; stop before apply. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: workspace, resource, action, plan_ref, impact, approval, drift. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
