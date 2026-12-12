# Secure Development: decision and record guidance

Library sources: SDLC-001 and SKILL-SPEC-001 v0.1.0; catalog entry SK-FND-010. No external conformity claim.

## Decision sequence
1. Identify assets, sensitive data, entry points, identities, trust boundaries and relevant threats; determine authorized review scope.
2. Apply least privilege, deny-by-default authorization, server-side access checks, input validation and safe output encoding; use parameterized data access and established cryptographic libraries.
3. Assess secrets handling, transport/storage protection, logging redaction, data minimization, retention and deletion; never copy real secrets into artifacts.
4. Inspect dependency and configuration risks, update provenance and exposure; distinguish scanner findings from confirmed exploitable defects and record tool coverage.
5. Define abuse and negative tests for authorization, validation and sensitive-data exposure; run only authorized isolated checks and capture results.
6. Prioritize findings by actual exposure and impact; propose fixes, verify remediation and escalate critical residual issues or missing evidence.

## Record interpretation
Each item describes one scoped observation or decision. Null means unknown or not collected; explain its significance, never treat it as a pass. Evidence references identify source, version, method and actual result. Redact secret values.

## Field inventory
- `asset`: record the applicable asset for this item; explain missing or inapplicable values.
- `trust_boundary`: record the applicable trust boundary for this item; explain missing or inapplicable values.
- `data_class`: record the applicable data class for this item; explain missing or inapplicable values.
- `control`: record the applicable control for this item; explain missing or inapplicable values.
- `finding_id`: record the applicable finding id for this item; explain missing or inapplicable values.
- `severity`: record the applicable severity for this item; explain missing or inapplicable values.
- `evidence_ref`: record the applicable evidence ref for this item; explain missing or inapplicable values.
- `remediation`: record the applicable remediation for this item; explain missing or inapplicable values.
- `verification`: record the applicable verification for this item; explain missing or inapplicable values.
- `residual_risk`: record the applicable residual risk for this item; explain missing or inapplicable values.
