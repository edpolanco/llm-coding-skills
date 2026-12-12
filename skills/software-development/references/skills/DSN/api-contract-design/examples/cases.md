# Api Contract Design: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
Specify paginated endpoint with invalid cursor response.

Apply the procedure in procedure.md to the scoped inputs. Record API contract, including operation, request_schema, response_schema, error, auth, idempotency, version; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
Removing a required response field breaks existing consumers; require migration.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
