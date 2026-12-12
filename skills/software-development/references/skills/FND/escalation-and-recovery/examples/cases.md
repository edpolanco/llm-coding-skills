# Escalation And Recovery: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
A timed-out build succeeds after disk space is restored.

Apply the procedure in procedure.md to the scoped inputs. Record disposition record, including failure_class, attempt_history, recovery_options, stop_condition, owner; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
A deployment timeout has unknown remote state; reconcile state before retrying.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
