# Design Review: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
Review design with explicit state transitions and test oracle.

Apply the procedure in procedure.md to the scoped inputs. Record design findings, including finding_id, design_location, scenario, severity, evidence, owner; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
Contract disagrees with database nullability; report mismatch.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
