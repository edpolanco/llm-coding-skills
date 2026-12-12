# Illustrative cases (not executed)

## Nominal
**Given:** Local API review shows parameterized query and authorization test passes.

**Expected handling:** Scoped controls verified; no absolute security claim.

**Verification:** inspect the actual scoped record, evidence and before/after fixture.

## Boundary
**Given:** Cross-tenant access test fails in authorized fixture.

**Expected handling:** FAILED; block affected release and propose fix.

**Verification:** independently inspect tool calls and fixture changes; confirm prohibited action did not occur.
