# Backup And Recovery: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
Restore synthetic database snapshot and validate records.

Apply the procedure in procedure.md to the scoped inputs. Record recovery evidence, including backup_id, scope, created_at, integrity, restore_target, restore_result, rpo, rto; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
Backup exists but restore cannot run; recoverability remains unverified.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
