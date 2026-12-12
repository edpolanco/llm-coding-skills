# Api Contract Design: method notes

Inputs: component design, consumers, compatibility policy.

## Decision and evidence rules
- Specify operation names, methods or messages, input/output schemas. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Define validation, authorization, error codes and retry semantics. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Specify pagination, idempotency and version compatibility where relevant. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Provide valid and invalid examples and contract test cases. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Check consumer compatibility and document breaking-change migration. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Removing a required response field breaks existing consumers; require migration. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: operation, request_schema, response_schema, error, auth, idempotency, version. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
