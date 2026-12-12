# Security Testing: method notes

Inputs: authorized scope, threat model, security controls, isolated target.

## Decision and evidence rules
- Confirm explicit target and permitted techniques. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Map controls to safe test cases using synthetic accounts/data. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Check authentication, authorization, validation and configuration within scope. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Capture minimal redacted evidence and severity without unnecessary exploitation. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Report gaps and remediation, retest authorized fixes. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
A discovered external service is outside authorized scope; do not test. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: control, target, test_case, observed, severity, evidence, remediation. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
