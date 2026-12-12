# Security Testing: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
Verify tenant A cannot read tenant B synthetic record.

Apply the procedure in procedure.md to the scoped inputs. Record security findings, including control, target, test_case, observed, severity, evidence, remediation; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
A discovered external service is outside authorized scope; do not test.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
