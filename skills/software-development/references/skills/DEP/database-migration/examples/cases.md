# Database Migration: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
Rehearse nullable column then backfill then constraint.

Apply the procedure in procedure.md to the scoped inputs. Record migration plan and evidence, including database, source_schema, target_schema, step, lock_risk, backfill, validation, recovery; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
Destructive migration has no tested recovery; block live execution.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
