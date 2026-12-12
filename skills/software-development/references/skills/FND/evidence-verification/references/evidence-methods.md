# Evidence methods (v0.1.0)
Internal guidance implementing SKILL-SPEC-001; not a certification standard.

| Claim | Useful direct evidence | Common false positive |
|---|---|---|
| Code exists | Inspect exact current path and relevant lines | File name alone |
| Build succeeds | Actual build command, exit, expected artifact inspection and matching baseline | Old artifact or zero exit from wrapper |
| Tests pass | Runner summary, selected tests, failures/skips, exit status, matching inputs | No tests collected; filtered suite called full suite |
| API meets contract | Contract checks on relevant version and environment | Example response only |
| Deployment healthy | Authorized read-only release identity and health checks within stated interval | CI completion alone |
| Vulnerability absent | Scoped scan with tool/database version and limitations | No finding treated as universal security |
| Requirement approved | Attributable authorized decision for exact version | Draft or unsigned report |

Independent corroboration means a genuinely different method or authorized reviewer, not rereading the same report. Record source dependencies. For pipelines, verify each necessary stage, not merely final wrapper status. Preserve contradictory results and distinguish a test assertion failure from a runner infrastructure failure. Redact secrets before retaining output; if redaction removes necessary evidence, use authorized secure reference or mark blocked. Record exact scope of any negative finding. For freshness, compare actual relevant inputs, including uncommitted files, generated artifacts, dependency lockfiles and environment configuration; do not collect secret values. If an immutable identity is unavailable, explain the limitation and use targeted current inspection where sufficient.
