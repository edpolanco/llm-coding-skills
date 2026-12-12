---
name: uml-modeling
description: Select, create, explain, and review UML models for software requirements, behavior, design, and architecture. Use when asked for UML, use-case, class, sequence, activity, state-machine, component, deployment, or other UML diagrams; when a software task would benefit from a concise model; or when checking an existing UML diagram for notation, consistency, and usefulness.
---

# UML Modeling

Use UML as a shared visual language for answering a specific modeling question. Follow the OMG Unified Modeling Language (UML) 2.5.1 specification, which the OMG catalog lists as the current formal UML specification. See [authoritative sources and diagram selection](references/uml-guide.md).

## Workflow

1. **Clarify the purpose from context.** Identify the system boundary, audience, modeling question, lifecycle stage, and whether the model describes the current system, a proposed design, or an implementation. Ask only if a missing detail changes the model materially.
2. **Decide whether a diagram helps.** Create one only when it makes structure, behavior, responsibility, or a decision easier to understand. Use the smallest set of diagram types that answers the question; don't create a full model by default.
3. **Select the view.** Use [the diagram-selection guide](references/uml-guide.md) to choose a structural, behavioral, or interaction diagram. Keep requirements, architecture, and detailed design views distinct when they answer different questions.
4. **Set the abstraction level.** Model domain concepts for analysis, design elements for technical decisions, or code-level details only when needed. Label assumptions, unknowns, scope, and intentional omissions. Never present inferred design as an observed code fact.
5. **Use notation consistently.** Follow UML 2.5.1 semantics. Name relationships and show relevant multiplicities, directions, guards, constraints, and ownership. Avoid decorative arrows, ambiguous line styles, and unexplained stereotypes. If using a simplified or UML-inspired notation, say so.
6. **Keep the model readable and useful.** Prefer a focused diagram over a dense one. Split unrelated views; hide irrelevant detail; avoid duplicating facts across diagrams unless they are consistent. Use stable names that match the requirements, code, and domain vocabulary.
7. **Deliver and check.** Provide the diagram in the requested format plus a short purpose statement, legend for non-obvious notation, and material assumptions. Check that the diagram answers its stated question, relationships are plausible, names are consistent, and no unsupported decisions are presented as facts. If generating syntax for a renderer, identify the notation/tool and do not claim rendering or validation unless performed.

## Related skills

- Use `domain-modeling-and-business-rules` to establish business semantics before modeling a domain whose rules are unsettled.
- Use `workflow-and-state-machine-design` to establish transition, timing, and failure semantics for activity and state machine views.

## Modeling pitfalls and safeguards

- UML diagrams are partial views of a model, not complete specifications by themselves. Pair them with textual requirements, acceptance criteria, API contracts, or constraints where precision is needed.
- Distinguish a **use case** (actor goal and system responsibility) from a user story or a detailed workflow. Use activity or sequence diagrams for flow and interaction detail.
- Distinguish **association**, **aggregation**, and **composition** only when their meaning matters. Do not use a hollow diamond as generic decoration or infer lifecycle ownership from a mere reference.
- In sequence diagrams, distinguish synchronous calls, asynchronous signals, returns, and lifeline creation/destruction only when relevant. Use guards for conditional paths and show alternate paths when they change requirements or design.
- In state machines, name states as stable conditions and transitions as events or triggers; show guards and effects only when they clarify behavior. Don't turn every field value into a state.
- Don't use UML to imply runtime behavior, deployment topology, security controls, data guarantees, or implementation completeness that has not been established.
- For a user-provided diagram, first report what it appears to claim; separate notation problems from missing domain facts and design choices. Recommend changes with a concrete reason.

## UML self-check before delivery

- Is the diagram's question, audience, boundary, abstraction level, and current/proposed status clear?
- Are the selected diagram type and relationship or message semantics appropriate for that question?
- Are meaningful alternate, error, concurrency, or lifecycle paths represented when they affect the requirements or design?
- Can every modeled fact be traced to a source or identified as an assumption, inference, or open question?
- Do related diagrams and written requirements agree, and are omitted details intentional?
- Is the output strict UML or a simplified notation, and is that stated accurately? Claim rendering or syntax validation only when it was checked.
