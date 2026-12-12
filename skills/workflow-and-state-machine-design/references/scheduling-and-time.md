# Scheduling and time

- Represent actual occurrences with instants and preserve the named time zone and local intent for recurring rules. Decide whose zone applies when staff or facilities differ. Record the business meaning of elapsed time, local wall-clock time, and local calendar days.
- Choose an explicit policy for local times that are skipped or repeated during a time change. A repeated occurrence needs an identity that distinguishes its chosen offset. Decide whether to skip, move, or review ambiguous future occurrences according to the project policy.
- Model overnight shifts with explicit start and end dates or instants. Define interval boundaries. Half-open intervals are a useful default when adjacent assignments can meet at the same instant. Evaluate overlaps across dates and time zones at the authoritative write, including competing requests.
- Distinguish a recurring series from its occurrences and overrides. Define what editing one, future, or all occurrences means. Protect completed history and reconcile previously dispatched reminders after edits or cancellations.
- Decide whether a deadline belongs to a shift, location, event, or business calendar. Persist the decision needed to explain a missed or moved deadline. Recover due work after downtime and recheck current state and timer version before applying it.

Verify a normal shift, overnight shift, adjacent assignments, conflicting overlapping writes, spring-forward gap, fall-back repeat, occurrence override, and an old timer firing after rescheduling. Use a controllable clock and fixed zone assumptions in tests.
