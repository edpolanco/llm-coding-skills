# Api Architecture: method notes

Inputs: architecture, consumer needs, integration constraints.

## Decision and evidence rules
- Identify producers, consumers, trust zones and integration use cases. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Compare synchronous, asynchronous and batch patterns. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Define ownership, authentication, reliability and failure semantics. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Establish versioning, idempotency, timeout and compatibility policy. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Trace interfaces to requirements and validate critical integration assumptions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
A synchronous dependency cannot meet required availability; revise design. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: interface, producer, consumer, pattern, auth_boundary, failure_policy. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
