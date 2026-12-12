# Application Pattern Catalog

Use this as a selection aid, not a checklist. The classic Gang of Four (GoF) catalog contains 23 object-oriented patterns grouped as creational, structural, and behavioral. The list below includes commonly useful GoF patterns plus widely used application patterns that are not GoF patterns. Check local framework and language idioms before implementing one.

## Creational patterns

| Pattern | Use when | Main cost or caution |
|---|---|---|
| **Factory Method / Factory** | A caller needs an object without depending on its concrete class, or construction includes a meaningful choice or setup sequence. | A factory can add indirection; a direct constructor is better when construction is simple and stable. |
| **Abstract Factory** | A component must create a compatible family of related objects, with the family varying by platform, tenant, or configuration. | Avoid when only one product type varies or configuration is simpler. |
| **Builder** | Construction has multiple meaningful steps, validation, or optional settings that would make constructors hard to read. | Do not build a builder for a small immutable value with a clear constructor. |
| **Prototype** | New instances should be based on copying a configured prototype and the type supports safe cloning. | Deep/shallow copy semantics and shared references can be error-prone. Prefer ordinary constructors or copy APIs when clearer. |
| **Singleton** | Exactly one shared instance is part of the intended lifetime and ownership model. | Global access and shared mutable state make testing, concurrency, and lifetime behavior harder. Prefer dependency injection lifetime configuration when available. |

## Structural patterns

| Pattern | Use when | Main cost or caution |
|---|---|---|
| **Adapter** | An existing component's interface does not match what a consumer needs. | Keep translation at the boundary; do not let vendor-specific types spread through core code. |
| **Bridge** | Two independently varying dimensions (such as abstraction and implementation) would otherwise create a growing class hierarchy. | Adds indirection; use only when both dimensions actually vary. |
| **Composite** | Callers should treat individual items and nested groups uniformly, such as a tree of UI controls or expression nodes. | The common interface may become awkward if leaf and group capabilities differ substantially. |
| **Decorator** | Behavior should be added around one implementation at runtime or by composition, such as caching, logging, or authorization. | Ordering and nested wrappers can be hard to inspect; use framework middleware when that is the established idiom. |
| **Facade** | A subsystem has a complex interface and clients need a small, stable set of common operations. | Do not make the facade a “god object” that accumulates unrelated business logic. |
| **Flyweight** | A very large number of similar objects share immutable intrinsic data, and memory use is measured as a problem. | Adds identity and shared-state complexity; measure before adopting. |
| **Proxy** | Access needs a stand-in that controls or delays interaction, such as remote access, lazy loading, or access checks. | A proxy can obscure latency, failure, or side effects; make those visible in the contract. |

## Behavioral patterns

| Pattern | Use when | Main cost or caution |
|---|---|---|
| **Chain of Responsibility** | A request may be handled by one of several ordered handlers, or processing steps should be composed. | Define who owns an unhandled request, ordering, and whether handlers may short-circuit. |
| **Command** | An action should be represented as data so it can be queued, logged, retried, scheduled, or undone. | Separate commands from simple method calls when those capabilities are actually needed. |
| **Interpreter** | A small, stable domain language needs to be parsed and evaluated. | For general-purpose or growing grammars, use a parser or established language tool. |
| **Iterator** | Consumers need to traverse a collection without depending on its internal representation. | Usually supplied by the language; implement custom traversal only when needed. |
| **Mediator** | Many peer objects are tightly coupled through many-to-many interactions, and a coordinator can centralize that collaboration. | The mediator can become another god object; split by responsibility. |
| **Memento** | State must be captured and restored without exposing its internal representation, such as undo or snapshots. | State size, versioning, and sensitive data retention need attention. |
| **Observer** | One in-process subject needs to notify a changing set of listeners. | Manage subscription lifetime, ordering, re-entrancy, and listener failures. Use a durable message/event design for cross-process guarantees. |
| **State** | An object's behavior and allowed transitions depend on its lifecycle state. | A state class per trivial state may be excessive; use an enum and focused transition logic when simpler. |
| **Strategy** | A behavior or policy has interchangeable implementations selected by input or context. | Avoid one-class-per-branch when a small conditional is easier to understand. |
| **Template Method** | Several algorithms share a stable sequence but allow selected steps to vary through inheritance. | Inheritance fixes the variation model; composition or Strategy is often more flexible. |
| **Visitor** | Many operations must be added over a stable set of element types, such as traversing an AST. | Adding new element types is costly; avoid if the type set changes frequently. |

## Common application-level patterns

| Pattern or technique | Use when | Main cost or caution |
|---|---|---|
| **Dependency Injection (DI)** | A component's dependencies should be supplied from outside so implementations and lifetimes can be configured and tested. | Keep the composition root explicit; avoid service locator calls and excessive constructor dependencies. DI is a technique, not a GoF pattern. |
| **Repository** | Domain logic needs a persistence boundary that expresses loading and saving domain aggregates without depending on storage details. | A generic CRUD wrapper can hide useful query capabilities or duplicate the ORM. It is optional; use it only when the boundary adds value. |
| **Unit of Work** | Related persistence changes must be committed or rolled back as one logical operation. | Many ORMs already provide this behavior. Do not add a duplicate transaction abstraction without a need. |
| **Specification** | A business rule or query predicate needs to be named, reused, composed, or tested independently. | Avoid building a query language for simple one-off predicates. |
| **Middleware / Pipeline** | Ordered cross-cutting or request-processing steps should wrap or transform a flow. | Keep order, short-circuiting, error handling, and state propagation explicit. |

## Distinguish neighboring concepts

- **Factory vs. DI:** A factory makes a specific creation decision or handles meaningful construction. DI supplies dependencies and lifetimes at composition boundaries. They can be used together but are not interchangeable.
- **Adapter vs. Facade:** An adapter changes an interface to match a consumer. A facade provides a simpler interface over a subsystem.
- **Decorator vs. Proxy:** Both wrap an object. A decorator primarily adds composable behavior; a proxy primarily controls access or stands in for another object.
- **Observer vs. publish-subscribe:** Observer usually describes direct in-process subscriptions. Publish-subscribe often describes a broker-mediated event channel; operational delivery guarantees require architectural decisions.
- **Strategy vs. State:** Strategy selects an interchangeable algorithm or policy. State represents a lifecycle condition that controls allowed behavior and transitions.
- **Repository vs. data-access object:** Repository models access in domain terms, often around aggregates. A data-access object focuses on persistence operations. Do not force domain semantics onto a simple CRUD application.

## References

- [Gang of Four catalog overview](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610)
- [.NET dependency injection](https://learn.microsoft.com/dotnet/core/extensions/dependency-injection/)
- [.NET dependency injection guidelines](https://learn.microsoft.com/dotnet/core/extensions/dependency-injection-guidelines)
- [.NET persistence layer and Repository guidance](https://learn.microsoft.com/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/infrastructure-persistence-layer-design)
