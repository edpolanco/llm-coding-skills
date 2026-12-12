# Infrastructure Architecture: method notes

Inputs: architecture, workload, availability and hosting constraints.

## Decision and evidence rules
- Map compute, storage, network and external dependencies. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Define environment separation, identity and least-privilege boundaries. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Size using workload assumptions and cost ranges. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Design availability, backup, failover and observability. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Compare topology alternatives and identify provisioning and operational validation. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Single-region topology cannot meet required regional failover objective. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: resource, environment, network_boundary, capacity_assumption, recovery, owner. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
