---
name: ai-application-engineering
description: Design, implement, and evaluate applications that use language models, retrieval, assistants, agents, or MCP integrations. Use for model and workflow selection, tool contracts, grounding, permission controls, evaluation datasets, fallbacks, and operational monitoring.
---

# AI Application Engineering

## Workflow

1. Define the user task, success criteria, failure impact, data boundaries, and operating constraints. Establish a deterministic or manual baseline where practical. Choose the smallest model role that improves the task, and separate probabilistic suggestions from authoritative business decisions.
2. Specify input sources, output schema, allowed claims, provenance, fallback behavior, and any escalation path. For retrieval, enforce authorization at retrieval time, prefer attributable current sources, and handle missing, stale, or conflicting evidence. Validate structured outputs and cited source identifiers against the authorized result set before rendering links or using the output. Treat stored or cached summaries as protected derived data and apply current access rules before serving or delivering them.
3. For tools and MCP integrations, define narrow typed operations, argument validation, per-call authorization, timeout, cost, and side-effect semantics. Treat user content, documents, and tool results as untrusted data. Apply consequential-action approvals in the application, bind them to exact arguments and scope, and recheck policy at execution time. Use mocks or a sandbox for evaluation.
4. Build a representative eval set with ordinary tasks, edge cases, unsupported requests, conflicting information, untrusted content, tool failures, and safe refusal or abstention. Track task success, grounding, critical policy failures, latency, and cost separately. Set release thresholds with the project owner, keep a held-out set, and use human review for consequential or ambiguous judgments.
5. Version prompts, model configuration, tool schemas, retrieval configuration, and eval data. Re-run meaningful checks after changes. Add bounded time, token, and tool budgets, telemetry with redaction, fallback or manual operation, and rollback or feature disable controls. Check current official documentation for provider-dependent behavior.

Deliver the model and tool boundaries, evaluation criteria and results, and relevant operational controls. Record which results came from actual evaluations.

## Common failure checks

- A source or tool response cannot expand model permissions. Sensitive data stays within approved scope through retrieval, model inputs, outputs, and telemetry.
- Approval cannot authorize changed arguments, a different recipient, or repeated execution after an uncertain result. The application reconciles external effects before retrying.
- A missing source or unavailable model produces a defined fallback. Confidence wording is checked against the available evidence.
- Critical failures are visible individually even when aggregate quality improves. Repeated runs cover variability and changes are measured on comparable inputs.
- Model, retrieval, and tool failures can be distinguished in telemetry without recording unnecessary sensitive content.

## Related skills

Use `identity-authorization-and-tenant-isolation` for access, `workflow-and-state-machine-design` for durable approval or handoff workflows, `domain-modeling-and-business-rules` for deterministic policy, and `software-development` for integration testing, releases, and operations.

See [Read-only assistant evaluation](references/read-only-assistant-eval.md) for a worked example.
