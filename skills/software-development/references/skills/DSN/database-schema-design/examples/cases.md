# Database Schema Design: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
Design unique order number and foreign-key integrity.

Apply the procedure in procedure.md to the scoped inputs. Record schema design, including entity, column, key, constraint, index, query, migration_step; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
Adding non-null column to populated table without backfill is unsafe.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
