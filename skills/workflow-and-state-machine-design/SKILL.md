---
name: workflow-and-state-machine-design
description: Design and verify business workflows and state machines. Use for approvals, handoffs, work queues, scheduling, timers, retries, multi-step jobs, orchestration, and decisions about workflow engines. Cover transitions, actor responsibilities, recovery, and concurrency.
---

# Workflow and State Machine Design

## Workflow

1. Identify the unit of work, accountable owner, starting event, terminal outcomes, and controls over consequential actions. Separate stable lifecycle states from events, assignment fields, and display labels. Capture cancellation, reopening, timeout, and administrative recovery where applicable.
2. Write a transition table with current state, event or command, eligible actor, business guards, next state, committed effects, and invalid or repeated-event outcome. Specify who owns each timer and how it is canceled, recovered, or reconciled after downtime.
3. Define atomic updates to workflow state, ownership, and required history. Choose an appropriate version check or transaction boundary for competing commands. For external effects, define durable delivery where required, idempotency identity and scope, retry conditions and limits, ordering assumptions, and reconciliation after uncertain outcomes. Distinguish dispatch from delivery and completion.
4. Choose an implementation that matches the lifecycle. Use ordinary application logic for a short deterministic process. Consider a persisted state machine when progress must survive restarts. Consider a workflow engine when durable timers, long-running orchestration, recovery visibility, or operational complexity justify it. Record how in-flight instances handle changes to rules or workflow definitions.
5. Verify permitted and forbidden transitions, races, restarts, duplicate or late events, and runtime failures. State what can commit when an external step fails. Provide a way to inspect stuck work and resume, cancel, compensate, or escalate under the applicable policy.

Deliver the transition table and focused scenario tests. Include deadlines, effect delivery, and recovery only where they matter.

## Common failure checks

- A duplicate command cannot repeat an irreversible effect. A lost response can be reconciled using a stable command or operation identity.
- Simultaneous valid commands produce a legal committed history. Stale timers and delayed events recheck current state before acting.
- A failed notification cannot silently change ownership or cause an already committed action to be retried from scratch.
- Long-running work remains explainable after a deployment, outage, or manual intervention. Compensation has defined limits and failure handling.
- A displayed status agrees with the authoritative state and identifies who can act next.

## Related skills

Use `domain-modeling-and-business-rules` for ownership and invariants, `identity-authorization-and-tenant-isolation` for actor and resource access, `uml-modeling` for diagrams, `data-persistence` for integrity and durable effects, and `software-development` for verification and release.

Read [Scheduling and time](references/scheduling-and-time.md) for shifts, recurring schedules, due times, and overlaps.
