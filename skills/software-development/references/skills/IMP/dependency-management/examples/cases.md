# Dependency Management: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
Update one vulnerable library within compatible range.

Apply the procedure in procedure.md to the scoped inputs. Record lockfile and risk findings, including package, old_version, new_version, reason, license, lockfile_diff, test; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
Resolver unexpectedly upgrades unrelated major dependencies; stop and narrow change.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
