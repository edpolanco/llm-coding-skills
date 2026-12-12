# Capability router

Links below are relative to this router file (inside `references/`). Read only the relevant procedure(s). Required dependencies describe package availability; execute only applicable prerequisites with evidence. For iterative routing, revisit impacted stages.

## Standalone specialist handoffs

Use these when the issue affects the deliverable. The procedure IDs below identify the bundled entry points that consume the specialist's outputs. Standalone skills are optional and available by name where installed.

| Signal | Specialist | Bundled entry points |
|---|---|---|
| Domain rules or ownership are missing, ambiguous, or conflicting | `domain-modeling-and-business-rules` | SK-REQ-001, SK-REQ-002, SK-REQ-005, SK-DSN-001, SK-DSN-003, SK-TST-002 |
| State, timers, handoffs, or recovery require explicit design | `workflow-and-state-machine-design` | SK-REQ-002, SK-REQ-003, SK-DSN-001, SK-DSN-004, SK-TST-004, SK-TST-005 |
| Membership, resource permissions, or tenant isolation affect the outcome | `identity-authorization-and-tenant-isolation` | SK-FND-010, SK-ARC-005, SK-DSN-002, SK-DSN-003, SK-TST-008 |
| A model retrieves information, uses tools, or produces user-facing decisions or suggestions | `ai-application-engineering` | SK-PLN-003, SK-DSN-006, SK-TST-001, SK-TST-004, SK-TST-010, SK-DEP-009, SK-OPS-001 |

## Bundled procedures

| ID | Capability | When to load | Procedure | Required dependencies |
|---|---|---|---|---|
| SK-FND-001 | context-management | Resolve task, repository policies and scope | [Procedure](skills/FND/context-management/procedure.md) | None |
| SK-FND-002 | evidence-verification | Check provenance, freshness and actual outcomes | [Procedure](skills/FND/evidence-verification/procedure.md) | None |
| SK-FND-003 | authority-and-safety | Identify permissions, trust boundaries and approval triggers | [Procedure](skills/FND/authority-and-safety/procedure.md) | None |
| SK-FND-004 | risk-assessment | Classify impact and select tailoring profile | [Procedure](skills/FND/risk-assessment/procedure.md) | SK-FND-001, SK-FND-003 |
| SK-FND-005 | artifact-traceability | Link versioned requirements, decisions, changes and checks | [Procedure](skills/FND/artifact-traceability/procedure.md) | SK-FND-002 |
| SK-FND-006 | tool-execution | Inspect and safely invoke tools | [Procedure](skills/FND/tool-execution/procedure.md) | SK-FND-003 |
| SK-FND-007 | version-control | Inspect diffs and preserve unrelated edits | [Procedure](skills/FND/version-control/procedure.md) | SK-FND-003, SK-FND-006 |
| SK-FND-008 | documentation | Produce and validate engineering documentation | [Procedure](skills/FND/documentation/procedure.md) | SK-FND-002 |
| SK-FND-009 | quality-gate-evaluation | Assess all applicable gate criteria and dispositions | [Procedure](skills/FND/quality-gate-evaluation/procedure.md) | SK-FND-002, SK-FND-003, SK-FND-005 |
| SK-FND-010 | secure-development | Apply security, privacy and secret-handling controls | [Procedure](skills/FND/secure-development/procedure.md) | SK-FND-003, SK-FND-004 |
| SK-FND-011 | configuration-management | Track environment and artifact versions | [Procedure](skills/FND/configuration-management/procedure.md) | SK-FND-006, SK-FND-007 |
| SK-FND-012 | change-control | Assess scope changes and invalidate stale evidence | [Procedure](skills/FND/change-control/procedure.md) | SK-FND-004, SK-FND-005 |
| SK-FND-013 | escalation-and-recovery | Handle blocked work, bounded retries and escalation | [Procedure](skills/FND/escalation-and-recovery/procedure.md) | SK-FND-002, SK-FND-003 |
| SK-FND-014 | technical-research | Evaluate source credibility and alternatives | [Procedure](skills/FND/technical-research/procedure.md) | SK-FND-002 |
| SK-PLN-001 | problem-definition | Define problem, stakeholders and desired outcomes | [Procedure](skills/PLN/problem-definition/procedure.md) | SK-FND-001 |
| SK-PLN-002 | codebase-discovery | Inspect structure, conventions and current behavior | [Procedure](skills/PLN/codebase-discovery/procedure.md) | SK-FND-001, SK-FND-006 |
| SK-PLN-003 | feasibility-analysis | Evaluate alternatives, resources and constraints | [Procedure](skills/PLN/feasibility-analysis/procedure.md) | SK-FND-004, SK-FND-014 |
| SK-PLN-004 | scope-definition | Set increment boundaries and success measures | [Procedure](skills/PLN/scope-definition/procedure.md) | SK-PLN-001, SK-FND-003 |
| SK-PLN-005 | delivery-planning | Sequence work, dependencies and milestones | [Procedure](skills/PLN/delivery-planning/procedure.md) | SK-PLN-004, SK-FND-004 |
| SK-REQ-001 | requirements-elicitation | Capture stakeholder needs and unresolved questions | [Procedure](skills/REQ/requirements-elicitation/procedure.md) | SK-FND-001 |
| SK-REQ-002 | requirements-analysis | Resolve conflicts and specify functional behavior | [Procedure](skills/REQ/requirements-analysis/procedure.md) | SK-REQ-001 |
| SK-REQ-003 | acceptance-criteria | Define measurable expected and failure behavior | [Procedure](skills/REQ/acceptance-criteria/procedure.md) | SK-REQ-002 |
| SK-REQ-004 | nonfunctional-requirements | Specify measurable quality, security and operational constraints | [Procedure](skills/REQ/nonfunctional-requirements/procedure.md) | SK-REQ-002, SK-FND-010 |
| SK-REQ-005 | requirements-validation | Inspect consistency, feasibility and testability | [Procedure](skills/REQ/requirements-validation/procedure.md) | SK-REQ-003, SK-REQ-004, SK-FND-005 |
| SK-ARC-001 | software-architecture | Define boundaries, components and interactions | [Procedure](skills/ARC/software-architecture/procedure.md) | SK-FND-004 |
| SK-ARC-002 | technology-selection | Compare stack choices against constraints | [Procedure](skills/ARC/technology-selection/procedure.md) | SK-FND-014 |
| SK-ARC-003 | data-architecture | Define ownership, storage and data flows | [Procedure](skills/ARC/data-architecture/procedure.md) | SK-ARC-001 |
| SK-ARC-004 | api-architecture | Define integration boundaries and communication patterns | [Procedure](skills/ARC/api-architecture/procedure.md) | SK-ARC-001 |
| SK-ARC-005 | threat-modeling | Identify assets, threats and mitigations | [Procedure](skills/ARC/threat-modeling/procedure.md) | SK-FND-010, SK-ARC-001 |
| SK-ARC-006 | infrastructure-architecture | Define hosting, network and runtime boundaries | [Procedure](skills/ARC/infrastructure-architecture/procedure.md) | SK-ARC-001 |
| SK-ARC-007 | architecture-decisions | Record alternatives and rationale | [Procedure](skills/ARC/architecture-decisions/procedure.md) | SK-FND-005 |
| SK-ARC-008 | architecture-review | Assess constraints, trade-offs and trust boundaries | [Procedure](skills/ARC/architecture-review/procedure.md) | SK-ARC-001, SK-FND-002 |
| SK-DSN-001 | component-design | Specify responsibilities, interfaces and failure behavior | [Procedure](skills/DSN/component-design/procedure.md) | SK-FND-001 |
| SK-DSN-002 | api-contract-design | Specify requests, responses, errors and compatibility | [Procedure](skills/DSN/api-contract-design/procedure.md) | SK-DSN-001 |
| SK-DSN-003 | database-schema-design | Specify entities, integrity, indexes and migration risks | [Procedure](skills/DSN/database-schema-design/procedure.md) | SK-DSN-001 |
| SK-DSN-004 | algorithm-design | Specify correctness, complexity and edge cases | [Procedure](skills/DSN/algorithm-design/procedure.md) | SK-DSN-001 |
| SK-DSN-005 | ui-ux-design | Specify flows, states and accessibility | [Procedure](skills/DSN/ui-ux-design/procedure.md) | SK-FND-001 |
| SK-DSN-006 | prototyping | Test uncertain design assumptions in isolated experiments | [Procedure](skills/DSN/prototyping/procedure.md) | SK-FND-004, SK-FND-006 |
| SK-DSN-007 | design-review | Check implementability, compatibility and testability | [Procedure](skills/DSN/design-review/procedure.md) | SK-FND-002 |
| SK-IMP-001 | repository-setup | Establish project structure and local development environment | [Procedure](skills/IMP/repository-setup/procedure.md) | SK-FND-007, SK-FND-011 |
| SK-IMP-002 | task-decomposition | Translate scoped changes into bounded tasks | [Procedure](skills/IMP/task-decomposition/procedure.md) | SK-FND-001 |
| SK-IMP-003 | code-implementation | Make scoped code changes consistent with existing design | [Procedure](skills/IMP/code-implementation/procedure.md) | SK-FND-007, SK-FND-006, SK-FND-010 |
| SK-IMP-004 | debugging | Reproduce and isolate defects then verify fixes | [Procedure](skills/IMP/debugging/procedure.md) | SK-FND-002, SK-FND-006 |
| SK-IMP-005 | refactoring | Improve structure while preserving specified behavior | [Procedure](skills/IMP/refactoring/procedure.md) | SK-FND-007, SK-FND-002 |
| SK-IMP-006 | dependency-management | Evaluate and safely update dependencies | [Procedure](skills/IMP/dependency-management/procedure.md) | SK-FND-010, SK-FND-011 |
| SK-IMP-007 | code-review | Inspect changes for correctness, security and maintainability | [Procedure](skills/IMP/code-review/procedure.md) | SK-FND-002, SK-FND-007 |
| SK-IMP-008 | build-management | Execute reproducible build and record outcomes | [Procedure](skills/IMP/build-management/procedure.md) | SK-FND-006, SK-FND-011 |
| SK-TST-001 | test-strategy | Select risk-based test levels and coverage | [Procedure](skills/TST/test-strategy/procedure.md) | SK-FND-004, SK-FND-005 |
| SK-TST-002 | test-case-design | Derive positive, negative and boundary tests | [Procedure](skills/TST/test-case-design/procedure.md) | SK-FND-005 |
| SK-TST-003 | unit-testing | Verify isolated behavior | [Procedure](skills/TST/unit-testing/procedure.md) | SK-TST-002, SK-FND-006 |
| SK-TST-004 | integration-testing | Verify component and external interface interactions | [Procedure](skills/TST/integration-testing/procedure.md) | SK-TST-002, SK-FND-006 |
| SK-TST-005 | end-to-end-testing | Verify user workflows and system behavior | [Procedure](skills/TST/end-to-end-testing/procedure.md) | SK-TST-002, SK-FND-006 |
| SK-TST-006 | regression-testing | Select and run checks for affected behavior | [Procedure](skills/TST/regression-testing/procedure.md) | SK-FND-005, SK-FND-006 |
| SK-TST-007 | performance-testing | Measure workload-specific latency, capacity and resources | [Procedure](skills/TST/performance-testing/procedure.md) | SK-TST-001, SK-FND-006 |
| SK-TST-008 | security-testing | Assess authorized security controls and vulnerabilities | [Procedure](skills/TST/security-testing/procedure.md) | SK-FND-010, SK-TST-001 |
| SK-TST-009 | static-analysis | Run appropriate non-executing checks | [Procedure](skills/TST/static-analysis/procedure.md) | SK-FND-006 |
| SK-TST-010 | acceptance-testing | Verify acceptance criteria against the increment | [Procedure](skills/TST/acceptance-testing/procedure.md) | SK-TST-002, SK-FND-002 |
| SK-TST-011 | defect-triage | Classify defects and disposition risks | [Procedure](skills/TST/defect-triage/procedure.md) | SK-FND-004, SK-FND-002 |
| SK-DEP-001 | ci-cd-engineering | Define build, test and delivery automation | [Procedure](skills/DEP/ci-cd-engineering/procedure.md) | SK-FND-006, SK-FND-011 |
| SK-DEP-002 | artifact-packaging | Package and identify deployable artifacts | [Procedure](skills/DEP/artifact-packaging/procedure.md) | SK-IMP-008 |
| SK-DEP-003 | infrastructure-as-code | Define and verify reproducible infrastructure changes | [Procedure](skills/DEP/infrastructure-as-code/procedure.md) | SK-FND-003, SK-FND-011 |
| SK-DEP-004 | environment-management | Validate environment configuration and isolation | [Procedure](skills/DEP/environment-management/procedure.md) | SK-FND-011, SK-FND-010 |
| SK-DEP-005 | database-migration | Plan and verify data changes and recovery | [Procedure](skills/DEP/database-migration/procedure.md) | SK-FND-003, SK-FND-004 |
| SK-DEP-006 | release-planning | Verify readiness, approvals and artifact identity | [Procedure](skills/DEP/release-planning/procedure.md) | SK-FND-009, SK-FND-003 |
| SK-DEP-007 | rollback-planning | Define recovery triggers and tested recovery path | [Procedure](skills/DEP/rollback-planning/procedure.md) | SK-FND-004, SK-FND-003 |
| SK-DEP-008 | deployment-execution | Execute authorized release and verify target | [Procedure](skills/DEP/deployment-execution/procedure.md) | SK-DEP-006, SK-DEP-007, SK-FND-006 |
| SK-DEP-009 | deployment-verification | Run smoke checks and verify operational handoff | [Procedure](skills/DEP/deployment-verification/procedure.md) | SK-FND-002, SK-FND-006 |
| SK-OPS-001 | system-observability | Define logs, metrics and traces | [Procedure](skills/OPS/system-observability/procedure.md) | SK-FND-010, SK-FND-006 |
| SK-OPS-002 | health-monitoring | Assess service indicators against objectives | [Procedure](skills/OPS/health-monitoring/procedure.md) | SK-FND-002 |
| SK-OPS-003 | incident-response | Triage and coordinate authorized containment and recovery | [Procedure](skills/OPS/incident-response/procedure.md) | SK-FND-003, SK-FND-013 |
| SK-OPS-004 | root-cause-analysis | Analyze evidence and contributing causes | [Procedure](skills/OPS/root-cause-analysis/procedure.md) | SK-FND-002 |
| SK-OPS-005 | vulnerability-management | Assess and prioritize security findings and remediation | [Procedure](skills/OPS/vulnerability-management/procedure.md) | SK-FND-010, SK-FND-004 |
| SK-OPS-006 | backup-and-recovery | Verify backup integrity and restoration | [Procedure](skills/OPS/backup-and-recovery/procedure.md) | SK-FND-003, SK-FND-006 |
| SK-OPS-007 | performance-optimization | Measure bottlenecks and validate improvements | [Procedure](skills/OPS/performance-optimization/procedure.md) | SK-FND-002, SK-FND-006 |
| SK-OPS-008 | operational-maintenance | Plan patches and routine maintenance | [Procedure](skills/OPS/operational-maintenance/procedure.md) | SK-FND-004, SK-FND-011 |
| SK-EVO-001 | change-impact-analysis | Identify affected artifacts, interfaces and risks | [Procedure](skills/EVO/change-impact-analysis/procedure.md) | SK-FND-005, SK-FND-004 |
| SK-EVO-002 | outcome-evaluation | Compare actual outcomes against success measures | [Procedure](skills/EVO/outcome-evaluation/procedure.md) | SK-FND-002 |
| SK-EVO-003 | technical-debt-assessment | Identify and prioritize maintainability liabilities | [Procedure](skills/EVO/technical-debt-assessment/procedure.md) | SK-FND-004 |
| SK-EVO-004 | feedback-analysis | Synthesize user and operational feedback | [Procedure](skills/EVO/feedback-analysis/procedure.md) | SK-FND-002 |
| SK-EVO-005 | modernization-planning | Evaluate replacement or incremental evolution | [Procedure](skills/EVO/modernization-planning/procedure.md) | SK-EVO-001, SK-FND-014 |
| SK-EVO-006 | software-decommissioning | Plan authorized retirement, transition and data handling | [Procedure](skills/EVO/software-decommissioning/procedure.md) | SK-EVO-001, SK-FND-003 |
| SK-PLN-900 | pln-stage-coordination | Select applicable stage activities and assess complete gate evidence | [Procedure](skills/PLN/pln-stage-coordination/procedure.md) | SK-FND-009, SK-FND-001, SK-FND-004 |
| SK-REQ-900 | req-stage-coordination | Select applicable stage activities and assess complete gate evidence | [Procedure](skills/REQ/req-stage-coordination/procedure.md) | SK-FND-009, SK-FND-001, SK-FND-004 |
| SK-ARC-900 | arc-stage-coordination | Select applicable stage activities and assess complete gate evidence | [Procedure](skills/ARC/arc-stage-coordination/procedure.md) | SK-FND-009, SK-FND-001, SK-FND-004 |
| SK-DSN-900 | dsn-stage-coordination | Select applicable stage activities and assess complete gate evidence | [Procedure](skills/DSN/dsn-stage-coordination/procedure.md) | SK-FND-009, SK-FND-001, SK-FND-004 |
| SK-IMP-900 | imp-stage-coordination | Select applicable stage activities and assess complete gate evidence | [Procedure](skills/IMP/imp-stage-coordination/procedure.md) | SK-FND-009, SK-FND-001, SK-FND-004 |
| SK-TST-900 | tst-stage-coordination | Select applicable stage activities and assess complete gate evidence | [Procedure](skills/TST/tst-stage-coordination/procedure.md) | SK-FND-009, SK-FND-001, SK-FND-004 |
| SK-DEP-900 | dep-stage-coordination | Select applicable stage activities and assess complete gate evidence | [Procedure](skills/DEP/dep-stage-coordination/procedure.md) | SK-FND-009, SK-FND-001, SK-FND-004 |
| SK-OPS-900 | ops-stage-coordination | Select applicable stage activities and assess complete gate evidence | [Procedure](skills/OPS/ops-stage-coordination/procedure.md) | SK-FND-009, SK-FND-001, SK-FND-004 |
| SK-EVO-900 | evo-stage-coordination | Select applicable stage activities and assess complete gate evidence | [Procedure](skills/EVO/evo-stage-coordination/procedure.md) | SK-FND-009, SK-FND-001, SK-FND-004 |
| SK-ORC-001 | sdlc-orchestration | Route authorized increments, coordinate stages and invalidate stale evidence | [Procedure](skills/ORC/sdlc-orchestration/procedure.md) | SK-PLN-900, SK-REQ-900, SK-ARC-900, SK-DSN-900, SK-IMP-900, SK-TST-900, SK-DEP-900, SK-OPS-900, SK-EVO-900 |
