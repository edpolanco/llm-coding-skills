# Rollback Planning: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
Rehearse restoring previous application artifact in staging.

Apply the procedure in procedure.md to the scoped inputs. Record rollback plan, including trigger, known_good_version, step, data_compatibility, verification, owner, recovery_time; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
Schema change makes old application incompatible; design forward recovery.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
