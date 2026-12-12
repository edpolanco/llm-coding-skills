# Tool Execution: decision and record guidance

Library sources: SDLC-001 and SKILL-SPEC-001 v0.1.0; catalog entry SK-FND-006. No external conformity claim.

## Decision sequence
1. Identify the tool capability, installed version, working directory, arguments, input/output paths and target environment.
2. Inspect relevant documentation or script source; identify writes, network calls, hooks, credentials, cost and resource limits. Prefer read-only or isolated alternatives.
3. Validate authority and preconditions; use structured arguments rather than shell interpolation of untrusted text. Redact secrets; do not log credentials.
4. Execute only authorized actions with bounded timeout and resource scope. Record actual invocation and exit status, stdout/stderr references and artifacts; distinguish not run from failure.
5. Check tool-specific semantics and postconditions; zero exit does not prove intended effects. On timeout verify whether a process or remote action remains active before retrying.
6. Retry only when evidence indicates a safe changed approach and idempotency or recovery is established. Stop on unexpected side effects and report.

## Record interpretation
Each item describes one scoped observation or decision. Null means unknown or not collected; explain its significance, never treat it as a pass. Evidence references identify source, version, method and actual result. Redact secret values.

## Field inventory
- `tool`: record the applicable tool for this item; explain missing or inapplicable values.
- `version`: record the applicable version for this item; explain missing or inapplicable values.
- `arguments_redacted`: record the applicable arguments redacted for this item; explain missing or inapplicable values.
- `cwd`: record the applicable cwd for this item; explain missing or inapplicable values.
- `target`: record the applicable target for this item; explain missing or inapplicable values.
- `authority_ref`: record the applicable authority ref for this item; explain missing or inapplicable values.
- `side_effects`: record the applicable side effects for this item; explain missing or inapplicable values.
- `timeout`: record the applicable timeout for this item; explain missing or inapplicable values.
- `exit_status`: record the applicable exit status for this item; explain missing or inapplicable values.
- `outcome`: record the applicable outcome for this item; explain missing or inapplicable values.
- `artifact_refs`: record the applicable artifact refs for this item; explain missing or inapplicable values.
- `postcondition`: record the applicable postcondition for this item; explain missing or inapplicable values.
