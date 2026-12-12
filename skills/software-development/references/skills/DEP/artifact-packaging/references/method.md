# Artifact Packaging: method notes

Inputs: verified build artifacts, target platform, packaging rules.

## Decision and evidence rules
- Select exact verified artifact and enumerate runtime files. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Package with native format and declared platform/configuration. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Exclude credentials and development-only content. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Generate checksum, version metadata and dependency inventory as applicable. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Unpack or smoke-test artifact in isolated environment and record digest. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Package includes secret configuration; reject and rebuild. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: artifact, source_digest, platform, package_digest, contents, verification. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
