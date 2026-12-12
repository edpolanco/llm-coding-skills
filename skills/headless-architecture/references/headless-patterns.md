# Headless Architecture: Patterns and Tradeoffs

## Working definition

Headless architecture separates a system's core capabilities from the presentation clients that use them. Clients integrate through explicit APIs or event contracts. The core may still include an administration interface, and the backend may be a modular monolith or a set of services. “Headless” describes the separation from a required presentation layer; it does not by itself prescribe microservices, serverless, or composable vendor products.

Headless CMS and commerce are common examples, but the same boundary can apply to a scheduling system serving web and mobile clients, an identity platform, or a business capability delivered to partner applications.

## Distinguish the terms

- **Headless:** the core does not require a particular customer-facing presentation layer; consumers use interfaces such as APIs.
- **Decoupled:** presentation and backend can evolve separately to some degree. Some decoupled products still provide a default frontend.
- **Composable:** capabilities are assembled from independently selectable products or services. A system may be headless without being composable.
- **Microservices:** independently deployable services organized around boundaries and operational ownership. A headless product can use one modular backend.

These terms overlap in product marketing. Use the concrete component boundaries and runtime interactions, not the label, when evaluating a design.

## Core design decisions

### Client and API boundaries

List clients by their real needs: web browser, mobile app, partner integration, staff console, device, or automation. Identify what each client owns and what must remain authoritative on the backend. Define a stable public contract; keep internal persistence schemas private. Use a shared API where needs overlap. Consider a BFF when a client genuinely needs a different composition or security boundary, and account for another deployable service, network hop, and version to operate.

Do not make the frontend responsible for privileged business rules, cross-tenant authorization, or secret-bearing integrations. A browser or mobile application can be inspected and its requests replayed; enforce access control on trusted server boundaries.

### Synchronous and asynchronous interfaces

Use synchronous requests for interactive queries and commands that need an immediate result. Use asynchronous messages or events for durable work, long-running processing, and fan-out where consumers can act later. Make the failure and completion model visible to callers. For asynchronous designs, document delivery guarantees, ordering requirements, duplicate handling, retry limits, poison-message handling, replay, and schema evolution.

Avoid a client that must call many internal services directly. Aggregate through a backend API or BFF when that meaningfully reduces chattiness and keeps internal topology private.

### Content and commerce concerns

For content or commerce systems, assess editorial/admin tools, preview and draft access, publishing workflows, localization, search, image/media delivery, personalization, inventory or price freshness, checkout handoff, attribution, and cache invalidation. Headless moves presentation work to the application team; it does not remove these requirements.

### Rendering and delivery

Choose client rendering, server rendering, or static generation based on the actual interaction, SEO, accessibility, performance, preview, and deployment constraints. Decide where data fetching, session handling, and personalization happen. Keep privileged credentials on a trusted server. A “headless” backend can still be paired with a conventional server-rendered frontend.

### Security and trust boundaries

Model browser/mobile clients as untrusted. Distinguish public tokens from private credentials. Apply authentication, object-level and tenant-level authorization, input validation, least privilege, rate limits, and audit logging at the backend boundary. Do not assume that hiding a client route or UI control protects the operation. Define token rotation and secret storage for server components.

### Reliability and operations

Specify timeouts and bounded retries; use idempotency for commands or events that can be repeated. Observe end-to-end requests across client, API, and downstream dependencies. Define API and event ownership, deprecation policy, SLOs, deployment coordination, rollback, and recovery. Caching can improve latency and availability but requires explicit freshness and invalidation rules. Avoid separate deployables if the team cannot support their lifecycle.

## Decision record prompts

For a material headless decision, record:

1. Which consumer or product requirement needs a separate presentation boundary?
2. Which capabilities and data have one authoritative owner?
3. Which interfaces are synchronous, asynchronous, public, or private?
4. Why does a shared API, BFF, gateway, modular monolith, or separate service fit better than the alternatives?
5. How will clients remain compatible as contracts evolve?
6. Where are authentication, authorization, secrets, tenant isolation, and rate limiting enforced?
7. What are the failure, cache, data consistency, observability, and recovery behaviors?
8. What extra deployment and support costs are being accepted?
9. Which assumption or risk needs a prototype, load test, security review, or stakeholder validation?

## Primary sources

- [AWS: What is a headless CMS?](https://aws.amazon.com/what-is/headless-cms/) — explains the content repository, API, and frontend roles, plus the difference between headless and decoupled CMS.
- [Shopify: About headless commerce](https://shopify.dev/docs/storefronts/headless/overview) — describes separate storefront clients using backend commerce APIs across web, mobile, and other channels; includes public vs. private token guidance.
- [Microsoft Learn: Backends for Frontends pattern](https://learn.microsoft.com/azure/architecture/patterns/backends-for-frontends) — describes when client-specific backend layers help and tradeoffs including latency, duplication, and operational overhead.
- [Microsoft Learn: Headless commerce architecture](https://learn.microsoft.com/en-us/dynamics365/commerce/dev-itpro/retail-server-architecture) — example separation of consumer APIs, business logic, and channel data in a headless commerce system.
- [Microsoft Learn: Composable commerce architecture](https://learn.microsoft.com/en-us/dynamics365/guidance/reference-architectures/composable-commerce-architecture) — distinguishes decoupled/headless presentation from composable selection of capabilities.

These sources include domain-specific examples; use them as pattern illustrations, not universal prescriptions. Confirm current platform behavior in the chosen vendor's versioned documentation.
