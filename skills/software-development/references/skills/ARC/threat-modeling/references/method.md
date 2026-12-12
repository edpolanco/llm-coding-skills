# Threat Modeling: method notes

Inputs: architecture, assets, data flows, trust boundaries.

## Decision and evidence rules
- Inventory assets, actors, entry points and trust boundaries. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Enumerate plausible threats by flow using a structured approach such as STRIDE. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Assess impact and preconditions with evidence. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Specify preventive, detective and recovery mitigations with owners. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Map mitigations to verification and record residual risk without accepting it. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
A sensitive data flow lacks an identified trust boundary; block dependent confidence. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: asset, flow, threat, precondition, mitigation, test, residual_risk. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
