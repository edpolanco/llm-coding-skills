# Artifact Packaging: illustrative cases

These are hypothetical, not executed evidence.

## Nominal
Package a verified CLI for its target platform.

Apply the procedure in procedure.md to the scoped inputs. Record versioned release package, including artifact, source_digest, platform, package_digest, contents, verification; attach actual evidence and report SUCCESS only if mandatory checks pass.

## Boundary
Package includes secret configuration; reject and rebuild.

Preserve the distinction between assessment findings and execution success; identify blocked dependent actions, do not fabricate missing results or grant authority.
