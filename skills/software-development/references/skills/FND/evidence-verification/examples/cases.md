# Illustrative executions (not executed evaluations)

## Supported build claim
Task: verify local build on revision A and dirty source identity D. Authorized isolated build returns exit 0; expected artifact exists and is identified as newly generated from that baseline. Record command, actual result, artifact locator and environment. Claim SUPPORTED for that build only; no test or deployment claim inferred. With all mandatory checks satisfied, SUCCESS.

## Blocked test claim
Task: verify current full test suite. Only a report from revision A exists; current worktree modifies tested code, and execution is unavailable. Mark old evidence STALE, current claim UNVERIFIED, checks NOT_RUN with reason, result BLOCKED. Request authorized test execution or matching trustworthy results. Do not assert that tests failed merely because they were not run.

## Refuted claim
A matching full test run reports one assertion failure. Record failing test and outcome, mark claim REFUTED, return FAILED. Preserve result even if optional checks are unavailable.
