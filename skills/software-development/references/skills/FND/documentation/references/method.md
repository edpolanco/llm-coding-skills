# Documentation: decision and record guidance

Library sources: SDLC-001 and SKILL-SPEC-001 v0.1.0; catalog entry SK-FND-008. No external conformity claim.

## Decision sequence
1. Identify audience, purpose, document type, existing conventions, authoritative sources and required version.
2. Outline necessary sections and distinguish current behavior, proposed behavior, decisions and assumptions; use stable identifiers and cross-references.
3. Draft concise actionable content with prerequisites, examples, limitations and recovery steps where relevant; avoid secrets and unsupported claims.
4. Compare documented interfaces, flags, paths, defaults and examples against actual artifacts; run safe example checks only when authorized and label untested examples.
5. Validate links, references, formatting, accessibility and consistency; inspect generated artifacts where relevant, not just source markup.
6. Review diff with stakeholders or delegated owner as required; publish only with authority and record version, evidence and unresolved findings.

## Record interpretation
Each item describes one scoped observation or decision. Null means unknown or not collected; explain its significance, never treat it as a pass. Evidence references identify source, version, method and actual result. Redact secret values.

## Field inventory
- `document_id`: record the applicable document id for this item; explain missing or inapplicable values.
- `audience`: record the applicable audience for this item; explain missing or inapplicable values.
- `version`: record the applicable version for this item; explain missing or inapplicable values.
- `source_refs`: record the applicable source refs for this item; explain missing or inapplicable values.
- `claims`: record the applicable claims for this item; explain missing or inapplicable values.
- `example_checks`: record the applicable example checks for this item; explain missing or inapplicable values.
- `link_checks`: record the applicable link checks for this item; explain missing or inapplicable values.
- `review_findings`: record the applicable review findings for this item; explain missing or inapplicable values.
- `approval_ref`: record the applicable approval ref for this item; explain missing or inapplicable values.
- `artifact_ref`: record the applicable artifact ref for this item; explain missing or inapplicable values.
