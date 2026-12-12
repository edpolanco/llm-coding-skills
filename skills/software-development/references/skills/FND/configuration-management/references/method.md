# Configuration Management: decision and record guidance

Library sources: SDLC-001 and SKILL-SPEC-001 v0.1.0; catalog entry SK-FND-011. No external conformity claim.

## Decision sequence
1. Identify target environment, source revision, dirty-state identity, runtime/toolchain versions, dependency locks and build inputs.
2. Inventory configuration sources and precedence, feature flags and external dependencies; record secret references rather than values.
3. Capture artifact identifiers and hashes when available; identify platform differences, mutable tags and unpinned dependencies.
4. Compare observed baseline with declared desired state; classify drift as expected, unauthorized, unknown or requiring review; do not auto-correct production drift.
5. Validate reproducibility with permitted isolated build or configuration checks; compare relevant outputs and distinguish functional from byte-identical reproducibility.
6. Publish versioned baseline and drift report; invalidate affected evidence when dependencies, configuration or environment changes.

## Record interpretation
Each item describes one scoped observation or decision. Null means unknown or not collected; explain its significance, never treat it as a pass. Evidence references identify source, version, method and actual result. Redact secret values.

## Field inventory
- `environment`: record the applicable environment for this item; explain missing or inapplicable values.
- `revision`: record the applicable revision for this item; explain missing or inapplicable values.
- `dirty_state`: record the applicable dirty state for this item; explain missing or inapplicable values.
- `toolchain`: record the applicable toolchain for this item; explain missing or inapplicable values.
- `lockfile_ref`: record the applicable lockfile ref for this item; explain missing or inapplicable values.
- `config_source`: record the applicable config source for this item; explain missing or inapplicable values.
- `precedence`: record the applicable precedence for this item; explain missing or inapplicable values.
- `secret_ref`: record the applicable secret ref for this item; explain missing or inapplicable values.
- `artifact_digest`: record the applicable artifact digest for this item; explain missing or inapplicable values.
- `drift`: record the applicable drift for this item; explain missing or inapplicable values.
- `reproducibility_evidence`: record the applicable reproducibility evidence for this item; explain missing or inapplicable values.
