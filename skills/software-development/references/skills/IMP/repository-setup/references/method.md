# Repository Setup: method notes

Inputs: authorized workspace, stack choice, repository baseline.

## Decision and evidence rules
- Inspect existing tree, instructions, dirty state and toolchain. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Reuse existing project conventions and initialize only missing authorized structure. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Pin or record dependency and runtime versions. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Configure local commands and secret-free example configuration. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Run minimal build/test or startup check and inspect changes. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Existing user files conflict with scaffolding; preserve and request decision. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: path, toolchain_version, setup_command, config_key, verification, change. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
