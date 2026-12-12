# Shift handoff example

These sample rules are hypothetical. A facility policy owner would confirm them before implementation.

| ID | Example rule | Owner and enforcement |
|---|---|---|
| H1 | An open task has exactly one accountable worker. | Scheduling and care operations agree on ownership. Enforce at the authoritative assignment write. |
| H2 | The outgoing worker remains accountable until a proposed recipient accepts. | Task workflow validates acceptance and changes ownership atomically. |
| H3 | A completed task cannot transfer ownership through a pending handoff. | Completion and acceptance use the same task version or transaction boundary. |
| H4 | The recipient must satisfy the approved assignment policy at acceptance time. | Check eligibility and access server-side. Record the approved policy inputs needed for audit. |

Ask who owns the task when the outgoing worker leaves before acceptance, whether a supervisor can override eligibility, and what deadline or escalation policy applies. Those are stakeholder decisions.

Verify successful transfer, ineligible recipient, no acceptance by the deadline, simultaneous completion and acceptance, and repeat submission after a lost response. In the race case, only a legal outcome should commit and its history should agree with the authoritative owner.
