# Static Analysis: method notes

Inputs: source baseline, language tools, analysis configuration.

## Decision and evidence rules
- Identify applicable linters, type checkers and static analyzers. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Inspect configuration, exclusions and versions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Run non-executing checks in authorized environment. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Classify findings by location, rule, severity and confidence. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Distinguish new findings, baseline findings, skipped paths and tool limitations. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Analyzer ignores changed directory; report coverage gap. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: tool, version, rule, location, severity, outcome, exclusion. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
