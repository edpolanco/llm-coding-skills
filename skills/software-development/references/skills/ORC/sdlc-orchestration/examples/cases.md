# Sdlc Orchestration: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
Route a localized bug through implementation and targeted regression without unnecessary deployment.

Apply the procedure in procedure.md to the scoped inputs. Record lifecycle execution record, including increment_id, profile, selected_stage, skill_id, dependency_state, artifact_ref, gate_status, invalidated_evidence, next_action; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
A requested production release lacks current approval; stop release while permitting independent safe work.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
