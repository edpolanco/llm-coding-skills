# Data Architecture: method notes

Inputs: architecture, data requirements, privacy and retention constraints.

## Decision and evidence rules
- Inventory logical entities, sensitivity and ownership. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Map create/read/update/delete flows and system of record. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Define consistency, transactional boundaries and replication needs. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Specify retention, access, encryption and recovery expectations. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Evaluate failure modes and trace data decisions to requirements. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Two services claim authoritative ownership of same mutable field; resolve ambiguity. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: entity, owner, system_of_record, flow, consistency, retention. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
