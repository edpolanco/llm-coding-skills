# Data Architecture: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
Define order ownership and asynchronous read model.

Apply the procedure in procedure.md to the scoped inputs. Record data architecture, including entity, owner, system_of_record, flow, consistency, retention; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
Two services claim authoritative ownership of same mutable field; resolve ambiguity.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
