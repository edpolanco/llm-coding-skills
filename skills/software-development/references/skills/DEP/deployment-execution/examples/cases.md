# Deployment Execution: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
Deploy approved artifact to isolated staging and verify version.

Apply the procedure in procedure.md to the scoped inputs. Record deployment record, including release_id, target, artifact_digest, step, actual_outcome, health, recovery_action; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
Command times out with unknown remote state; reconcile before retry.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
