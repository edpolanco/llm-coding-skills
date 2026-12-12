# Algorithm Design: method notes

Inputs: problem contract, input constraints, correctness and complexity targets.

## Decision and evidence rules
- Specify input/output domain and invariants. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Compare candidate approaches with complexity and trade-offs. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Select algorithm and describe pseudocode and termination. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Reason about correctness and numeric, empty, duplicate and adversarial cases. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Derive oracle tests and benchmark assumptions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Quadratic approach exceeds declared maximum input size; choose alternative. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: input_domain, invariant, pseudocode, time_complexity, space_complexity, edge_case. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
