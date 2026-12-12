# Component Design: method notes

Inputs: architecture, requirement IDs, repository conventions.

## Decision and evidence rules
- Define responsibility, invariants and explicit non-responsibilities. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Specify public interface, inputs, outputs and validation. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Model state transitions and dependency interactions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Define error propagation, concurrency and resource lifecycle. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Derive implementation and test obligations linked to requirements. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Unclear concurrent update semantics make design unimplementable. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: component, interface, invariant, state_transition, error_behavior, test_obligation. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
