# Change Control: decision and record guidance

Library sources: SDLC-001 and SKILL-SPEC-001 v0.1.0; catalog entry SK-FND-012. No external conformity claim.

## Decision sequence
1. Identify change request, rationale, requester, affected baseline and exact delta; distinguish correction within existing scope from material scope change.
2. Use traceability links to map affected requirements, components, tests, security controls, dependencies and operational artifacts; record uncertain impacts.
3. Reassess risk profile, compatibility, costs, schedule, migration and rollback needs; identify required decision owners and approvals.
4. Classify decision as within delegated scope, pending approval, approved, rejected or deferred. Do not execute expanded scope until authorized.
5. For approved changes update versioned artifacts and traceability; mark affected prior evidence and gate decisions stale and plan targeted revalidation.
6. After authorized implementation compare actual delta with approved change, verify follow-ups and record residual risks and next actions.

## Record interpretation
Each item describes one scoped observation or decision. Null means unknown or not collected; explain its significance, never treat it as a pass. Evidence references identify source, version, method and actual result. Redact secret values.

## Field inventory
- `change_id`: record the applicable change id for this item; explain missing or inapplicable values.
- `requester`: record the applicable requester for this item; explain missing or inapplicable values.
- `baseline_version`: record the applicable baseline version for this item; explain missing or inapplicable values.
- `delta`: record the applicable delta for this item; explain missing or inapplicable values.
- `rationale`: record the applicable rationale for this item; explain missing or inapplicable values.
- `affected_artifacts`: record the applicable affected artifacts for this item; explain missing or inapplicable values.
- `risk_profile`: record the applicable risk profile for this item; explain missing or inapplicable values.
- `decision`: record the applicable decision for this item; explain missing or inapplicable values.
- `approval_ref`: record the applicable approval ref for this item; explain missing or inapplicable values.
- `invalidated_evidence`: record the applicable invalidated evidence for this item; explain missing or inapplicable values.
- `revalidation_plan`: record the applicable revalidation plan for this item; explain missing or inapplicable values.
