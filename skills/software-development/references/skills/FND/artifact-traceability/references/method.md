# Artifact Traceability: decision and record guidance

Library sources: SDLC-001 and SKILL-SPEC-001 v0.1.0; catalog entry SK-FND-005. No external conformity claim.

## Decision sequence
1. Inventory artifacts with stable IDs, versions, locations, owners and current scope; distinguish missing artifacts from unavailable ones.
2. Create typed directed links such as derives_from, implements, verifies, supersedes and mitigates; cite the actual source for each relationship.
3. Check endpoint existence, version compatibility and semantic relevance; a test link is not a passing test.
4. Calculate coverage against the applicable requirement set; identify orphan requirements, unverified implementations and unexplained changes separately.
5. On change traverse affected links, mark stale evidence and downstream artifacts for reassessment; retain historical links and avoid deleting history.
6. Export the traceability record and report gaps, scope exclusions and owners for resolution.

## Record interpretation
Each item describes one scoped observation or decision. Null means unknown or not collected; explain its significance, never treat it as a pass. Evidence references identify source, version, method and actual result. Redact secret values.

## Field inventory
- `artifact_id`: record the applicable artifact id for this item; explain missing or inapplicable values.
- `version`: record the applicable version for this item; explain missing or inapplicable values.
- `location`: record the applicable location for this item; explain missing or inapplicable values.
- `owner`: record the applicable owner for this item; explain missing or inapplicable values.
- `link_type`: record the applicable link type for this item; explain missing or inapplicable values.
- `source_id`: record the applicable source id for this item; explain missing or inapplicable values.
- `target_id`: record the applicable target id for this item; explain missing or inapplicable values.
- `evidence_ref`: record the applicable evidence ref for this item; explain missing or inapplicable values.
- `freshness`: record the applicable freshness for this item; explain missing or inapplicable values.
- `gap`: record the applicable gap for this item; explain missing or inapplicable values.
