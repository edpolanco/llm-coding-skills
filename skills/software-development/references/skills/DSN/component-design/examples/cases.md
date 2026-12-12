# Component Design: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
Design a cache with expiration and bounded memory.

Apply the procedure in procedure.md to the scoped inputs. Record component specification, including component, interface, invariant, state_transition, error_behavior, test_obligation; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
Unclear concurrent update semantics make design unimplementable.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
