# Code Review: method notes

Inputs: diff, requirements, base revision, repository conventions.

## Decision and evidence rules
- Read base and changed behavior including surrounding code. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Trace changes to requirements and inspect correctness, failure handling and security. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Check tests for meaningful assertions and missing edge cases. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Record actionable findings with file/line, severity, consequence and evidence. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Separate verified findings from suggestions and identify unrun checks. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
A review sees no tests executed; do not claim suite passed. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: finding_id, file, line, severity, consequence, evidence, recommendation. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
