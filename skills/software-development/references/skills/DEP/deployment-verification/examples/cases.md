# Deployment Verification: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
Verify deployed version and synthetic health transaction.

Apply the procedure in procedure.md to the scoped inputs. Record deployment evidence, including target, expected_digest, observed_digest, smoke_check, health_metric, threshold, handoff; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
Pipeline green but running version is old; report failure.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
