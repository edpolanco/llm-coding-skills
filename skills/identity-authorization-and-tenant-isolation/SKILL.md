---
name: identity-authorization-and-tenant-isolation
description: Design and defensively verify identity, access control, and tenant isolation for applications, APIs, jobs, integrations, and data. Use for roles, resource ownership, organization and site scope, delegated access, revocation, permission matrices, and access-control reviews.
---

# Identity, Authorization, and Tenant Isolation

## Workflow

1. Inventory users, service identities, integrations, support roles, resources, operations, tenant and site boundaries, and data classifications. Diagram trust boundaries where helpful. Define authoritative sources of identity and membership, including how grants change or expire.
2. Design a permission matrix with subject or role, operation, resource, tenant or site relationship, conditions, enforcement point, and expected decision. Use roles for stable job functions and relationships or attributes for resource-dependent decisions. Deny by default and distinguish authentication, membership, and the permission to act on this resource.
3. Enforce decisions on trusted server paths for objects, operations, and fields where required. Apply tenancy to queries and writes using verified context and resource ownership. Cover list, search, exports, bulk actions, caches, object storage, background jobs, and integrations. Apply current permissions to derived data such as cached summaries and queued reports before access or delivery. Centralize policy where useful and consider storage-layer enforcement as an additional control.
4. Define session and credential lifecycle, service scopes, temporary grants, revocation behavior, and audit events. Document how delegated service calls preserve user and tenant scope. Give support access an explicit purpose, duration, and review trail. Minimize sensitive fields in logs and audit records.
5. Verify allowed and denied outcomes with synthetic identities and data in an authorized test environment. Cover access after role or membership changes, resource movement, ambiguous scope, stale sessions, retries, and indirect paths. Report the scope tested and any unverified enforcement points.

Deliver the permission matrix, enforcement map, grant lifecycle, and verification evidence relevant to the task. For changes to an existing product, address users and resources created before the change.

## Common failure checks

- User-supplied tenant identifiers, UI state, and cached role data cannot grant access on their own.
- A valid role in one tenant does not authorize the same action in another. Site permissions are checked independently where the policy requires them.
- A denied record cannot leak through search results, aggregate counts, attachments, exports, or notifications where policy protects those details.
- Background jobs and model tools operate within their defined scope. Revocation behavior is explicit for queued jobs and long-lived sessions.
- Conditional and temporary grants expire as intended. Audit records identify actor, action, scope, and outcome with minimal sensitive content.

## Related skills

Use `software-development` for secure development, threat modeling, and defensive verification. Pair with `headless-architecture` for channel boundaries, `data-persistence` for storage isolation, `workflow-and-state-machine-design` for transition permissions, and `ai-application-engineering` for model-mediated access.

See [Facility access example](references/facility-access.md) for a synthetic authorization matrix.
