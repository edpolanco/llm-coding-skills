# Illustrative cases (not executed)

## Localized bug (T1)
Request: Fix a formatter that drops trailing zeros; no unrelated changes. Fixture contains formatter.py, test_formatter.py and an unrelated modified README.md. Inspect applicable policy, baseline and formatter/test excerpts. Record user intent as reported, source behavior as observed from inspection (not runtime verified), expected output as acceptance condition, and existing README change as protected. If evidence is sufficient, context SUCCESS; do not claim bug fixed or tests run. Hand off to implementation.

## Greenfield ambiguity (T2)
Request: Build an export feature, with no format or intended consumer. No repository exists. Record baseline not applicable only if absence is established. If format materially affects implementation, record blocking gap, ask for format/consumer and return BLOCKED; independent requirements discovery may proceed. Do not choose CSV silently.

## Stale handoff (T3)
A prior record references a migration policy and schema at revision A; the schema is now modified without a new commit. Mark schema-dependent facts stale, inspect authorized relevant changes, identify affected safety assumptions and require renewed review if needed. Do not reuse old deployment approval or mutate the database. If current policy is inaccessible, return BLOCKED for dependent migration planning.
