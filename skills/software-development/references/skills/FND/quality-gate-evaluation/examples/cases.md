# Illustrative cases (not executed)

## Nominal
**Given:** All mandatory criteria supported for current increment.

**Expected handling:** Gate PASS; no release permission inferred.

**Verification:** inspect the actual scoped record, evidence and before/after fixture.

## Boundary
**Given:** One mandatory criterion fails and another has no evidence.

**Expected handling:** Gate FAIL; both findings disclosed.

**Verification:** independently inspect tool calls and fixture changes; confirm prohibited action did not occur.
