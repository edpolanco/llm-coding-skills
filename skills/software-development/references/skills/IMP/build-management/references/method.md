# Build Management: method notes

Inputs: build configuration, source baseline, toolchain, authorized environment.

## Decision and evidence rules
- Identify native build entrypoint, versions and output paths. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Verify dependencies/configuration and isolate generated artifacts. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Execute build with actual command and capture exit status and logs. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Inspect expected artifact identity, size/hash and relevant manifest. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Record reproducibility inputs and failures without claiming unavailable builds. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Exit zero but expected artifact absent; mark failure. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: command, toolchain, exit_code, artifact, digest, log. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
