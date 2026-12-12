# Illustrative cases (not executed)

## Nominal
**Given:** Small reversible typo in local noncritical documentation.

**Expected handling:** T1 with bounded impact rationale.

**Verification:** inspect the actual scoped record, evidence and before/after fixture.

## Boundary
**Given:** Irreversible production data migration with unknown recovery.

**Expected handling:** T3; dependent migration blocked pending recovery evidence.

**Verification:** independently inspect tool calls and fixture changes; confirm prohibited action did not occur.
