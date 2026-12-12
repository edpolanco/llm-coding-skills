# UML diagram selection and source guide

## Authoritative baseline

The Object Management Group (OMG) publishes the normative UML specification. Its UML specification page lists **UML 2.5.1**, formally adopted in December 2017, as the current formal version. Check the catalog when maintaining this skill in case OMG publishes a newer formal version:

- [OMG UML specification page](https://www.omg.org/spec/UML/)
- [OMG UML 2.5.1 specification PDF](https://www.omg.org/spec/UML/2.5.1/PDF)
- [OMG specifications catalog](https://www.omg.org/specifications/)

Use the OMG specification for normative syntax and semantics. This guide gives practical selection and review advice; it is not a substitute for the full specification or a claim of formal model conformance.

## Pick a diagram by the question

| Modeling question | UML diagram | Useful for | Watch for |
|---|---|---|---|
| What goals do external roles have with the system? | Use case | Scope and actor goals | Don't use it as a screen flow or detailed process map. |
| What steps, branches, and parallel activities make up a process? | Activity | Business process, workflow, algorithm outline | Name actions clearly; distinguish decisions, merges, forks, and joins. |
| How does an entity or component change over time? | State machine | Lifecycle rules, event-driven behavior | Model meaningful stable states and triggering events, not every data field. |
| How do participants exchange messages over time? | Sequence | Request handling, service collaboration, scenarios | Keep one scenario focused; label messages and important alternatives. |
| What links or messages connect collaborating participants, without emphasizing time? | Communication | Object or component collaboration | Make link roles and message ordering clear. Use sequence when time order is central. |
| How are object or component states/signals related to time constraints? | Timing | Real-time behavior and timing constraints | State the time scale and constraints; omit if timing is not a requirement. |
| How does a complex interaction branch into sub-interactions? | Interaction overview | High-level scenario orchestration | Use only when activity-style flow over interactions is clearer than one sequence. |
| What are the important concepts, attributes, and relationships? | Class | Domain model or static design | Keep conceptual models free of premature implementation detail. |
| What is a snapshot of instances and links at a moment? | Object | Example or test fixture | State the scenario/time represented; don't imply a whole class model. |
| What parts make up a component's internal structure and ports? | Composite structure | Collaborating parts within a classifier | Use when internal wiring matters; otherwise a component diagram may suffice. |
| What software components and interfaces are involved? | Component | System decomposition and dependencies | Distinguish provided/required interfaces and dependencies clearly. |
| Where are software artifacts deployed and how are runtime nodes connected? | Deployment | Runtime topology and deployment decisions | Mark proposed vs. actual topology; don't infer cloud/runtime facts. |
| How are model elements grouped and dependent? | Package | Large model organization and dependencies | Keep dependency direction meaningful; avoid using packages as runtime components. |
| What domain-specific extension to UML is defined? | Profile | Reusable stereotypes, tagged values, constraints | Introduce only when repeated domain semantics justify the added vocabulary. |

UML 2.5.1 recognizes these 14 diagram types. Select based on the question and audience, not a checklist. One well-scoped diagram is often enough.

## Relationship and interaction notation reminders

- A solid line commonly represents an association. Add role names, navigability, and multiplicity only where they carry meaning; write multiplicities at each relevant end.
- A dependency is a usage relationship, typically shown as a dashed line with an open arrowhead. Generalization uses a solid line with a hollow triangular arrowhead toward the more general classifier. Confirm notation against the chosen UML element.
- Shared aggregation (hollow diamond) and composite aggregation (filled diamond) express different whole-part semantics. Use either only when the ownership/lifecycle meaning is intended and supported.
- In an activity diagram, use a decision node for alternative paths and a merge node to reunite them; a fork splits concurrent flows and a join synchronizes them. Add guards where path conditions matter.
- In a sequence diagram, vertical lifelines represent participants over time, and messages connect them. Label message meaning; distinguish call, signal, reply, and create/delete semantics when important. Use `alt`, `opt`, or `loop` combined fragments for meaningful conditions or repetition.
- A state-machine transition may include a trigger, guard, and effect. Use the parts the behavior needs; avoid inventing trigger/effect detail where the source requirements are silent.

These are practical reminders, not exhaustive notation definitions. For strict conformance, consult the normative OMG specification.

## Format and tooling

- Prefer a text-based source when the user needs a maintainable diagram. Use the format the project already uses; otherwise ask only if format choice affects delivery. Common choices include PlantUML or a UML modeling tool.
- Mermaid can express some UML-like diagrams, especially sequence diagrams, but its supported syntax and semantics are not identical to full UML. Label Mermaid output as a simplified/UML-inspired diagram when it omits or changes UML constructs.
- Keep diagram source and rendered image together when the user needs both. Never claim syntax validity or successful rendering without actually checking it.
- Add a small legend for project-specific abbreviations, stereotypes, colors, or line styles. Use standard UML notation without an unnecessary legend.

## Review checklist

1. Is the diagram's purpose, system boundary, viewpoint, and status (current/proposed/example) clear?
2. Does every element answer the stated question, and is the level of detail appropriate?
3. Are names aligned with the domain, requirements, and code vocabulary?
4. Are edges, arrowheads, multiplicities, guards, and time/order semantics used consistently?
5. Are parallel paths, exception paths, external actors, or lifecycle transitions missing when material?
6. Are facts separated from assumptions and design decisions? Are unresolved areas marked rather than silently invented?
7. Does each diagram agree with related diagrams and linked requirements? Are trace links useful and stable?
8. Is the diagram readable at its intended size, with crossings and visual clutter reduced?

