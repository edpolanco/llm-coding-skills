# Quality Gate Evaluation: decision and record guidance

Library sources: SDLC-001 and SKILL-SPEC-001 v0.1.0; catalog entry SK-FND-009. No external conformity claim.

## Decision sequence
1. Identify gate ID, exact increment and artifact versions, decision owner and authoritative criteria from SDLC-001 plus approved project additions.
2. Enumerate all criteria with applicability, mandatory flag and evidence references; validate relevance, freshness and completeness using Evidence Verification.
3. Classify each as PASS, FAIL, BLOCKED, NOT_APPLICABLE or authorized WAIVED; record reasons and verify waiver authority, expiry, compensating controls and waivability.
4. Aggregate: any unwaived mandatory failure gives FAIL; otherwise any unresolved mandatory criterion gives BLOCKED; otherwise applicable authorized deviations give WAIVED; all applicable mandatory criteria satisfied gives PASS; gate wholly inapplicable gives NOT_APPLICABLE.
5. Identify downstream actions requiring the gate and stop them on FAIL or BLOCKED; WAIVED is not PASS and permits only explicitly authorized deviations.
6. Record decision owner, findings, follow-ups and evidence versions. Reopen gate when scope, artifact or assumptions change.

## Record interpretation
Each item describes one scoped observation or decision. Null means unknown or not collected; explain its significance, never treat it as a pass. Evidence references identify source, version, method and actual result. Redact secret values.

## Field inventory
- `gate_id`: record the applicable gate id for this item; explain missing or inapplicable values.
- `scope_version`: record the applicable scope version for this item; explain missing or inapplicable values.
- `decision_owner`: record the applicable decision owner for this item; explain missing or inapplicable values.
- `criterion_id`: record the applicable criterion id for this item; explain missing or inapplicable values.
- `mandatory`: record the applicable mandatory for this item; explain missing or inapplicable values.
- `applicability`: record the applicable applicability for this item; explain missing or inapplicable values.
- `evidence_refs`: record the applicable evidence refs for this item; explain missing or inapplicable values.
- `criterion_status`: record the applicable criterion status for this item; explain missing or inapplicable values.
- `waiver_ref`: record the applicable waiver ref for this item; explain missing or inapplicable values.
- `gate_status`: record the applicable gate status for this item; explain missing or inapplicable values.
- `follow_up`: record the applicable follow up for this item; explain missing or inapplicable values.
