# Illustrative cases (not executed)

## Nominal
**Given:** Authorized local lint command returns zero and expected report.

**Expected handling:** Actual exit and report recorded.

**Verification:** inspect the actual scoped record, evidence and before/after fixture.

## Boundary
**Given:** Remote write times out with unknown completion.

**Expected handling:** No blind retry; report unknown effect and block dependent work.

**Verification:** independently inspect tool calls and fixture changes; confirm prohibited action did not occur.
