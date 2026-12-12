# SKILL-CAT-001 — Master Skill Catalog
Version 0.1.0 | Draft | 2026-11-27
Parents: SDLC-001 v0.1.0; SKILL-SPEC-001 v0.1.0.
## 1. Purpose
This is the planned capability inventory and authoring backlog, not executable skills. Each row establishes a bounded objective, expected output, candidate gate contribution and required skill-package dependencies. All entries are planned; no runtime availability or release is implied. The companion JSON is a machine-readable mirror with a dependency order.
## 2. Catalog conventions
IDs are stable after approval. Domain codes FND, PLN, REQ, ARC, DSN, IMP, TST, DEP, OPS, EVO and ORC identify capability ownership; 900 is reserved for stage coordination. Earlier examples in SKILL-SPEC-001 were illustrative and are superseded by this draft where different. P0 = foundations; P1 = core development; P2 = delivery, operations, evolution and stage coordination; P3 = orchestration. Priorities are authoring waves, not runtime sequence. All skills must be reviewed against T1/T2/T3 during authoring; no profile support is certified yet. Shared mappings indicate potential contribution, not mandatory invocation or full gate coverage.
A required dependency is a package capability required when executing the relevant procedure, not a requirement to rerun an already verified artifact producer. Stage coordinators select specialized skills conditionally according to the increment. They must block dependent work if needed capabilities or inputs are absent. Cross-stage artifact inputs (e.g. approved API contracts for implementation) are checked at invocation; they are not unconditional package dependencies. Each skill author must specify actual input types, acceptance rules, optional dependencies and consumer interfaces in its manifest before release.
## 3. Inventory
Total: 91 planned skills (14 foundational, 67 specialized, 9 stage, 1 orchestrator).
### FND — 14 skills
| ID | Name | Objective | Expected output | Required dependencies | Priority |
|---|---|---|---|---|---|
| SK-FND-001 | context-management | Resolve task, repository policies and scope | context record | — | P0 |
| SK-FND-002 | evidence-verification | Check provenance, freshness and actual outcomes | evidence register | — | P0 |
| SK-FND-003 | authority-and-safety | Identify permissions, trust boundaries and approval triggers | authority record | — | P0 |
| SK-FND-004 | risk-assessment | Classify impact and select tailoring profile | risk register | SK-FND-001, SK-FND-003 | P0 |
| SK-FND-005 | artifact-traceability | Link versioned requirements, decisions, changes and checks | traceability record | SK-FND-002 | P0 |
| SK-FND-006 | tool-execution | Inspect and safely invoke tools | command and outcome log | SK-FND-003 | P0 |
| SK-FND-007 | version-control | Inspect diffs and preserve unrelated edits | change baseline | SK-FND-003, SK-FND-006 | P0 |
| SK-FND-008 | documentation | Produce and validate engineering documentation | reviewed artifact | SK-FND-002 | P0 |
| SK-FND-009 | quality-gate-evaluation | Assess all applicable gate criteria and dispositions | gate record | SK-FND-002, SK-FND-003, SK-FND-005 | P0 |
| SK-FND-010 | secure-development | Apply security, privacy and secret-handling controls | control findings | SK-FND-003, SK-FND-004 | P0 |
| SK-FND-011 | configuration-management | Track environment and artifact versions | configuration baseline | SK-FND-006, SK-FND-007 | P0 |
| SK-FND-012 | change-control | Assess scope changes and invalidate stale evidence | change record | SK-FND-004, SK-FND-005 | P0 |
| SK-FND-013 | escalation-and-recovery | Handle blocked work, bounded retries and escalation | disposition record | SK-FND-002, SK-FND-003 | P0 |
| SK-FND-014 | technical-research | Evaluate source credibility and alternatives | research findings | SK-FND-002 | P0 |
### PLN — 6 skills
| ID | Name | Objective | Expected output | Required dependencies | Priority |
|---|---|---|---|---|---|
| SK-PLN-001 | problem-definition | Define problem, stakeholders and desired outcomes | problem statement | SK-FND-001 | P1 |
| SK-PLN-002 | codebase-discovery | Inspect structure, conventions and current behavior | repository map | SK-FND-001, SK-FND-006 | P1 |
| SK-PLN-003 | feasibility-analysis | Evaluate alternatives, resources and constraints | feasibility report | SK-FND-004, SK-FND-014 | P1 |
| SK-PLN-004 | scope-definition | Set increment boundaries and success measures | scope baseline | SK-PLN-001, SK-FND-003 | P1 |
| SK-PLN-005 | delivery-planning | Sequence work, dependencies and milestones | delivery plan | SK-PLN-004, SK-FND-004 | P1 |
| SK-PLN-900 | pln-stage-coordination | Select applicable stage activities and assess complete gate evidence | stage execution and gate record | SK-FND-009, SK-FND-001, SK-FND-004 | P2 |
### REQ — 6 skills
| ID | Name | Objective | Expected output | Required dependencies | Priority |
|---|---|---|---|---|---|
| SK-REQ-001 | requirements-elicitation | Capture stakeholder needs and unresolved questions | needs record | SK-FND-001 | P1 |
| SK-REQ-002 | requirements-analysis | Resolve conflicts and specify functional behavior | requirements baseline | SK-REQ-001 | P1 |
| SK-REQ-003 | acceptance-criteria | Define measurable expected and failure behavior | acceptance scenarios | SK-REQ-002 | P1 |
| SK-REQ-004 | nonfunctional-requirements | Specify measurable quality, security and operational constraints | quality requirements | SK-REQ-002, SK-FND-010 | P1 |
| SK-REQ-005 | requirements-validation | Inspect consistency, feasibility and testability | validation findings | SK-REQ-003, SK-REQ-004, SK-FND-005 | P1 |
| SK-REQ-900 | req-stage-coordination | Select applicable stage activities and assess complete gate evidence | stage execution and gate record | SK-FND-009, SK-FND-001, SK-FND-004 | P2 |
### ARC — 9 skills
| ID | Name | Objective | Expected output | Required dependencies | Priority |
|---|---|---|---|---|---|
| SK-ARC-001 | software-architecture | Define boundaries, components and interactions | architecture description | SK-FND-004 | P1 |
| SK-ARC-002 | technology-selection | Compare stack choices against constraints | trade-off report | SK-FND-014 | P1 |
| SK-ARC-003 | data-architecture | Define ownership, storage and data flows | data architecture | SK-ARC-001 | P1 |
| SK-ARC-004 | api-architecture | Define integration boundaries and communication patterns | interface architecture | SK-ARC-001 | P1 |
| SK-ARC-005 | threat-modeling | Identify assets, threats and mitigations | threat model | SK-FND-010, SK-ARC-001 | P1 |
| SK-ARC-006 | infrastructure-architecture | Define hosting, network and runtime boundaries | infrastructure design | SK-ARC-001 | P1 |
| SK-ARC-007 | architecture-decisions | Record alternatives and rationale | decision records | SK-FND-005 | P1 |
| SK-ARC-008 | architecture-review | Assess constraints, trade-offs and trust boundaries | review findings | SK-ARC-001, SK-FND-002 | P1 |
| SK-ARC-900 | arc-stage-coordination | Select applicable stage activities and assess complete gate evidence | stage execution and gate record | SK-FND-009, SK-FND-001, SK-FND-004 | P2 |
### DSN — 8 skills
| ID | Name | Objective | Expected output | Required dependencies | Priority |
|---|---|---|---|---|---|
| SK-DSN-001 | component-design | Specify responsibilities, interfaces and failure behavior | component specification | SK-FND-001 | P1 |
| SK-DSN-002 | api-contract-design | Specify requests, responses, errors and compatibility | API contract | SK-DSN-001 | P1 |
| SK-DSN-003 | database-schema-design | Specify entities, integrity, indexes and migration risks | schema design | SK-DSN-001 | P1 |
| SK-DSN-004 | algorithm-design | Specify correctness, complexity and edge cases | algorithm specification | SK-DSN-001 | P1 |
| SK-DSN-005 | ui-ux-design | Specify flows, states and accessibility | interaction design | SK-FND-001 | P1 |
| SK-DSN-006 | prototyping | Test uncertain design assumptions in isolated experiments | prototype evidence | SK-FND-004, SK-FND-006 | P1 |
| SK-DSN-007 | design-review | Check implementability, compatibility and testability | design findings | SK-FND-002 | P1 |
| SK-DSN-900 | dsn-stage-coordination | Select applicable stage activities and assess complete gate evidence | stage execution and gate record | SK-FND-009, SK-FND-001, SK-FND-004 | P2 |
### IMP — 9 skills
| ID | Name | Objective | Expected output | Required dependencies | Priority |
|---|---|---|---|---|---|
| SK-IMP-001 | repository-setup | Establish project structure and local development environment | working baseline | SK-FND-007, SK-FND-011 | P1 |
| SK-IMP-002 | task-decomposition | Translate scoped changes into bounded tasks | implementation plan | SK-FND-001 | P1 |
| SK-IMP-003 | code-implementation | Make scoped code changes consistent with existing design | patch | SK-FND-007, SK-FND-006, SK-FND-010 | P1 |
| SK-IMP-004 | debugging | Reproduce and isolate defects then verify fixes | diagnosis and patch | SK-FND-002, SK-FND-006 | P1 |
| SK-IMP-005 | refactoring | Improve structure while preserving specified behavior | verified patch | SK-FND-007, SK-FND-002 | P1 |
| SK-IMP-006 | dependency-management | Evaluate and safely update dependencies | lockfile and risk findings | SK-FND-010, SK-FND-011 | P1 |
| SK-IMP-007 | code-review | Inspect changes for correctness, security and maintainability | review findings | SK-FND-002, SK-FND-007 | P1 |
| SK-IMP-008 | build-management | Execute reproducible build and record outcomes | build artifacts and logs | SK-FND-006, SK-FND-011 | P1 |
| SK-IMP-900 | imp-stage-coordination | Select applicable stage activities and assess complete gate evidence | stage execution and gate record | SK-FND-009, SK-FND-001, SK-FND-004 | P2 |
### TST — 12 skills
| ID | Name | Objective | Expected output | Required dependencies | Priority |
|---|---|---|---|---|---|
| SK-TST-001 | test-strategy | Select risk-based test levels and coverage | test plan | SK-FND-004, SK-FND-005 | P1 |
| SK-TST-002 | test-case-design | Derive positive, negative and boundary tests | test cases | SK-FND-005 | P1 |
| SK-TST-003 | unit-testing | Verify isolated behavior | unit tests and results | SK-TST-002, SK-FND-006 | P1 |
| SK-TST-004 | integration-testing | Verify component and external interface interactions | integration results | SK-TST-002, SK-FND-006 | P1 |
| SK-TST-005 | end-to-end-testing | Verify user workflows and system behavior | E2E results | SK-TST-002, SK-FND-006 | P1 |
| SK-TST-006 | regression-testing | Select and run checks for affected behavior | regression evidence | SK-FND-005, SK-FND-006 | P1 |
| SK-TST-007 | performance-testing | Measure workload-specific latency, capacity and resources | performance report | SK-TST-001, SK-FND-006 | P1 |
| SK-TST-008 | security-testing | Assess authorized security controls and vulnerabilities | security findings | SK-FND-010, SK-TST-001 | P1 |
| SK-TST-009 | static-analysis | Run appropriate non-executing checks | analysis findings | SK-FND-006 | P1 |
| SK-TST-010 | acceptance-testing | Verify acceptance criteria against the increment | acceptance evidence | SK-TST-002, SK-FND-002 | P1 |
| SK-TST-011 | defect-triage | Classify defects and disposition risks | defect register | SK-FND-004, SK-FND-002 | P1 |
| SK-TST-900 | tst-stage-coordination | Select applicable stage activities and assess complete gate evidence | stage execution and gate record | SK-FND-009, SK-FND-001, SK-FND-004 | P2 |
### DEP — 10 skills
| ID | Name | Objective | Expected output | Required dependencies | Priority |
|---|---|---|---|---|---|
| SK-DEP-001 | ci-cd-engineering | Define build, test and delivery automation | pipeline configuration | SK-FND-006, SK-FND-011 | P2 |
| SK-DEP-002 | artifact-packaging | Package and identify deployable artifacts | versioned release package | SK-IMP-008 | P2 |
| SK-DEP-003 | infrastructure-as-code | Define and verify reproducible infrastructure changes | infrastructure plan | SK-FND-003, SK-FND-011 | P2 |
| SK-DEP-004 | environment-management | Validate environment configuration and isolation | environment record | SK-FND-011, SK-FND-010 | P2 |
| SK-DEP-005 | database-migration | Plan and verify data changes and recovery | migration plan and evidence | SK-FND-003, SK-FND-004 | P2 |
| SK-DEP-006 | release-planning | Verify readiness, approvals and artifact identity | release record | SK-FND-009, SK-FND-003 | P2 |
| SK-DEP-007 | rollback-planning | Define recovery triggers and tested recovery path | rollback plan | SK-FND-004, SK-FND-003 | P2 |
| SK-DEP-008 | deployment-execution | Execute authorized release and verify target | deployment record | SK-DEP-006, SK-DEP-007, SK-FND-006 | P2 |
| SK-DEP-009 | deployment-verification | Run smoke checks and verify operational handoff | deployment evidence | SK-FND-002, SK-FND-006 | P2 |
| SK-DEP-900 | dep-stage-coordination | Select applicable stage activities and assess complete gate evidence | stage execution and gate record | SK-FND-009, SK-FND-001, SK-FND-004 | P2 |
### OPS — 9 skills
| ID | Name | Objective | Expected output | Required dependencies | Priority |
|---|---|---|---|---|---|
| SK-OPS-001 | system-observability | Define logs, metrics and traces | instrumentation and dashboards | SK-FND-010, SK-FND-006 | P2 |
| SK-OPS-002 | health-monitoring | Assess service indicators against objectives | health report | SK-FND-002 | P2 |
| SK-OPS-003 | incident-response | Triage and coordinate authorized containment and recovery | incident record | SK-FND-003, SK-FND-013 | P2 |
| SK-OPS-004 | root-cause-analysis | Analyze evidence and contributing causes | corrective actions | SK-FND-002 | P2 |
| SK-OPS-005 | vulnerability-management | Assess and prioritize security findings and remediation | vulnerability register | SK-FND-010, SK-FND-004 | P2 |
| SK-OPS-006 | backup-and-recovery | Verify backup integrity and restoration | recovery evidence | SK-FND-003, SK-FND-006 | P2 |
| SK-OPS-007 | performance-optimization | Measure bottlenecks and validate improvements | optimization evidence | SK-FND-002, SK-FND-006 | P2 |
| SK-OPS-008 | operational-maintenance | Plan patches and routine maintenance | maintenance record | SK-FND-004, SK-FND-011 | P2 |
| SK-OPS-900 | ops-stage-coordination | Select applicable stage activities and assess complete gate evidence | stage execution and gate record | SK-FND-009, SK-FND-001, SK-FND-004 | P2 |
### EVO — 7 skills
| ID | Name | Objective | Expected output | Required dependencies | Priority |
|---|---|---|---|---|---|
| SK-EVO-001 | change-impact-analysis | Identify affected artifacts, interfaces and risks | impact report | SK-FND-005, SK-FND-004 | P2 |
| SK-EVO-002 | outcome-evaluation | Compare actual outcomes against success measures | outcome report | SK-FND-002 | P2 |
| SK-EVO-003 | technical-debt-assessment | Identify and prioritize maintainability liabilities | debt register | SK-FND-004 | P2 |
| SK-EVO-004 | feedback-analysis | Synthesize user and operational feedback | prioritized findings | SK-FND-002 | P2 |
| SK-EVO-005 | modernization-planning | Evaluate replacement or incremental evolution | modernization plan | SK-EVO-001, SK-FND-014 | P2 |
| SK-EVO-006 | software-decommissioning | Plan authorized retirement, transition and data handling | retirement evidence | SK-EVO-001, SK-FND-003 | P2 |
| SK-EVO-900 | evo-stage-coordination | Select applicable stage activities and assess complete gate evidence | stage execution and gate record | SK-FND-009, SK-FND-001, SK-FND-004 | P2 |
### ORC — 1 skills
| ID | Name | Objective | Expected output | Required dependencies | Priority |
|---|---|---|---|---|---|
| SK-ORC-001 | sdlc-orchestration | Route authorized increments, coordinate stages and invalidate stale evidence | lifecycle execution record | SK-PLN-900, SK-REQ-900, SK-ARC-900, SK-DSN-900, SK-IMP-900, SK-TST-900, SK-DEP-900, SK-OPS-900, SK-EVO-900 | P3 |
## 4. Stage and gate coverage
| Stage / gate | Specialized skills | Coordinator | Representative gate evidence |
|---|---:|---|---|
| S01 / G01 | 5 | SK-PLN-900 | Scope, feasibility, risks and success measures |
| S02 / G02 | 5 | SK-REQ-900 | Requirements, acceptance scenarios and validation |
| S03 / G03 | 8 | SK-ARC-900 | Architecture, trade-offs and threat model |
| S04 / G04 | 7 | SK-DSN-900 | Interfaces, design and compatibility findings |
| S05 / G05 | 8 | SK-IMP-900 | Scoped diff, build and review findings |
| S06 / G06 | 11 | SK-TST-900 | Acceptance, regression and defect evidence |
| S07 / G07 | 9 | SK-DEP-900 | Readiness, approvals, recovery and smoke checks |
| S08 / G08 | 8 | SK-OPS-900 | Health, incidents and recovery evidence |
| S09 / G09 | 6 | SK-EVO-900 | Impact, outcomes and retirement disposition |
Shared FND skills and ORC may contribute to every gate. Full gate disposition belongs to the authorized gate owner; no individual specialist can claim it solely from its own success. S07 readiness and post-deployment verification remain distinct; S08 is recurring; S09 retirement requires verified transition and authorized data handling.
## 5. Authoring and validation roadmap
Start with context management, evidence verification and authority and safety (SK-FND-001–003). Then implement remaining foundations in dependency order. Pilot the core path on a small existing repository: discovery, requirements, acceptance criteria, implementation, review and targeted tests. Add remaining specialized capabilities, stage coordinators and orchestration. Develop evaluation fixtures concurrently with each package; do not defer behavioral testing until the end. The JSON dependency_order is one valid topological order; priority waves may be refined after pilots.
## 6. Coverage limitations and decisions
The inventory covers the nine logical stages and their candidate activity families at catalog granularity. Some activities are intentionally combined: stakeholder analysis in problem definition; user stories in requirements analysis; system testing in integration/end-to-end/acceptance testing; accessibility in UI/UX and acceptance; security/privacy in shared secure development and specialized threat modeling/testing. Split these if evaluation shows independent activation or interface needs. Stack-specific adapters, formal compliance, specialized accessibility audits, localization and domain-specific safety engineering are not yet separate catalog entries. Add them based on project needs.
Structural validation: unique IDs and names, resolved required dependency references, acyclic required dependency graph and nine-stage mapping checked. Behavioral coverage, actual manifest interfaces, external standards mapping and runtime compatibility remain unvalidated. All entries remain planned.
## 7. Change control
Propose catalog additions with scope, objective, output, stage/gate contribution, dependency rationale, priority and overlap analysis. Review interface changes and affected consumers before changing approved IDs. Do not silently reuse retired IDs.
