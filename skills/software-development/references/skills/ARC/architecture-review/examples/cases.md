# Architecture Review: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
Review design with explicit timeout and ownership policies.

Apply the procedure in procedure.md to the scoped inputs. Record review findings, including finding_id, requirement, location, severity, evidence, remediation; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
A critical trust boundary is omitted; report finding and block gate recommendation.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
