# Ci Cd Engineering: method notes

Inputs: repository build/test commands, release policy, CI environment.

## Decision and evidence rules
- Map triggers and stages to build, test and artifact requirements. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Define least-privilege job identities and protect secrets from untrusted changes. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Pin execution dependencies and define cache keys from lockfiles. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Configure checks, artifact promotion and approval gates. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Validate pipeline syntax and run authorized disposable jobs before claiming success. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Untrusted fork job has release credentials; prohibit exposure. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: trigger, job, permission, command, artifact, approval, validation. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
