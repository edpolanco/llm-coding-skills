# Illustrative cases (not executed)

## Nominal
**Given:** REQ-1 linked to code revision and executed matching test.

**Expected handling:** Verified link with evidence reference.

**Verification:** inspect the actual scoped record, evidence and before/after fixture.

## Boundary
**Given:** Requirement changes but test report references old version.

**Expected handling:** Old evidence stale; new coverage unverified.

**Verification:** independently inspect tool calls and fixture changes; confirm prohibited action did not occur.
