---
name: application-design-patterns
description: Select, explain, and implement object-oriented and application-level design patterns that address concrete code structure problems. Use when designing or refactoring classes, modules, object creation, dependencies, data access boundaries, algorithms, event notification, or workflow behavior; when comparing patterns such as Strategy, Factory, Adapter, Decorator, Observer, Command, State, Repository, or Unit of Work; or when reviewing whether a pattern is justified. Do not use this skill to choose the overall system architecture or deployment topology.
---

# Application Design Patterns

Choose a pattern only when it clarifies a real design pressure in the code. Treat patterns as adaptable solutions, not mandatory templates. Prefer the simplest design that meets current requirements and leaves reasonable room for likely change.

## Workflow

1. **Locate the design problem.** Inspect the relevant code, framework conventions, and existing abstractions. State the pressure in plain terms: for example, callers choose among algorithms, object creation is scattered, an external API leaks into domain code, or conditionals are growing around lifecycle state.
2. **Set the scope.** Keep this skill to object, class, module, and application-internal concerns. If the decision changes system boundaries, deployment units, data ownership, or cross-service communication, use `software-architecture-patterns` as well. If it is specifically about decoupling a product's capabilities from its presentation clients, also use `headless-architecture`.
3. **Compare the smallest plausible options.** Include a direct implementation as a baseline. Select a pattern only if it improves the relevant changeability, cohesion, coupling, testability, or clarity enough to justify its indirection and maintenance cost.
4. **Fit the pattern to the language and framework.** Prefer built-in language features and established framework idioms where they express the same idea more clearly. Do not reproduce class-heavy examples mechanically in a language with functions, algebraic data types, or framework-provided services.
5. **Define the boundary and behavior.** Identify responsibilities, inputs and outputs, object lifetimes, error behavior, state ownership, and any concurrency or transaction guarantees. Keep abstractions narrow and name them after domain behavior rather than the pattern when that is clearer.
6. **Implement within the existing design.** Preserve public contracts and repository conventions unless the task calls for a change. Avoid introducing a framework, service locator, global mutable state, or speculative extension point just to support the pattern.
7. **Explain and verify.** Summarize the problem, selected pattern (or why none is needed), alternatives, and tradeoff. Verify the affected behavior using the repository's applicable development workflow; distinguish checks performed from checks not performed.

## Selection cues

Use [Pattern catalog](references/pattern-catalog.md) for concise definitions, fit signals, and costs. Start with these cues:

| Design pressure | Candidate |
|---|---|
| A caller should not construct or choose a concrete implementation | Factory or dependency injection |
| Several interchangeable algorithms or policies are selected by context | Strategy |
| A dependency has an incompatible interface | Adapter |
| Callers must coordinate many subsystem operations | Facade |
| Optional cross-cutting behavior should wrap an object | Decorator or middleware |
| Many consumers react to a change without direct references | Observer or publish-subscribe |
| An action must be queued, logged, retried, scheduled, or undone | Command |
| Behavior depends on a lifecycle state and state-specific rules | State |
| A complex object has many optional construction steps | Builder |
| A request should pass through ordered handlers | Chain of Responsibility or a pipeline |
| Persistence concerns are leaking into domain behavior | Repository, but first check what the ORM already supplies |

These are candidate mappings, not automatic prescriptions. For example, a modest `if` or `switch` may be clearer than Strategy; a constructor may be clearer than a Factory; and an ORM's `DbContext` may already provide repository and unit-of-work behavior.

## Pattern pitfalls and guardrails

- Do not add a pattern merely to make code “extensible,” to match a diagram, or to demonstrate pattern knowledge.
- Do not introduce an interface for every class. Add an abstraction where it creates a useful boundary, enables a needed substitution, or protects a meaningful dependency direction.
- Keep dependency injection composition at the application boundary. Avoid resolving arbitrary services at runtime through a service locator.
- Use Singleton only for a genuinely shared lifetime; assess mutable state, thread safety, test isolation, and lifetime capture.
- Keep synchronous in-process notification distinct from durable cross-process messaging. If delivery, retries, ordering, or schema evolution matter across services, consult the architecture skill.
- Do not mistake patterns for principles. SOLID, cohesion, encapsulation, explicit ownership, and clear contracts inform pattern selection but do not require a named pattern.

## Self-check before recommending or implementing

- Is the design pressure visible in current requirements or code, or is the pattern speculative?
- Has the direct language/framework idiom been compared as a baseline?
- Are ownership, lifetime, state, error behavior, and concurrency or transaction guarantees clear where relevant?
- Do tests exercise the behavior and meaningful boundary or failure cases, rather than merely confirming that pattern-shaped classes exist?
- Does the pattern reduce coupling or complexity enough to justify its extra indirection and ongoing maintenance?

## Related skills

- Use `domain-modeling-and-business-rules` to establish business rules before selecting patterns that encode them.
- Use `workflow-and-state-machine-design` to define legal transitions and durability requirements before selecting a State pattern or workflow implementation.

## Expected output

For design advice or a review, provide:

- The observed design pressure and its evidence in the code or requirements.
- The simplest viable option and the selected pattern, if one is justified.
- Why the pattern fits, plus its main complexity or maintenance cost.
- The relevant boundary, responsibilities, and contract.
- Focused implementation and verification notes.

For a coding task, implement the requested change rather than returning only a pattern recommendation.
