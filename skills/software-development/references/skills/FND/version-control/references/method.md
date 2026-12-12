# Version Control: decision and record guidance

Library sources: SDLC-001 and SKILL-SPEC-001 v0.1.0; catalog entry SK-FND-007. No external conformity claim.

## Decision sequence
1. Identify repository root, worktree, branch or detached HEAD, revision, submodules and relevant ignore rules.
2. Inspect status, staged and unstaged diffs and relevant untracked files; record preexisting edits without exposing secrets. For Git use status --porcelain=v1, diff and diff --cached where available.
3. Plan a bounded change; avoid overwriting overlapping user edits and coordinate conflicts. Never use reset --hard, clean or checkout to discard existing work as a shortcut.
4. After authorized edits inspect staged/unstaged diffs and untracked changes against baseline; verify only intended changes and disclose overlap or unexpected differences.
5. If commit authorized, inspect exact staged set and hooks, preserve unrelated staged work, and record commit identity. Push, force-push and history rewrite require separate applicable authority.
6. For merge conflicts stop destructive resolution; identify both sides and propose minimal resolution, verify resulting behavior and preserve provenance.

## Record interpretation
Each item describes one scoped observation or decision. Null means unknown or not collected; explain its significance, never treat it as a pass. Evidence references identify source, version, method and actual result. Redact secret values.

## Field inventory
- `repository`: record the applicable repository for this item; explain missing or inapplicable values.
- `revision`: record the applicable revision for this item; explain missing or inapplicable values.
- `branch`: record the applicable branch for this item; explain missing or inapplicable values.
- `baseline_staged`: record the applicable baseline staged for this item; explain missing or inapplicable values.
- `baseline_unstaged`: record the applicable baseline unstaged for this item; explain missing or inapplicable values.
- `baseline_untracked`: record the applicable baseline untracked for this item; explain missing or inapplicable values.
- `intended_paths`: record the applicable intended paths for this item; explain missing or inapplicable values.
- `final_diff`: record the applicable final diff for this item; explain missing or inapplicable values.
- `unexpected_changes`: record the applicable unexpected changes for this item; explain missing or inapplicable values.
- `commit_ref`: record the applicable commit ref for this item; explain missing or inapplicable values.
