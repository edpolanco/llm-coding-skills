# Facility access example

Use the facility and site boundaries below only for this hypothetical application.

| Subject | Operation | Resource and scope | Expected decision |
|---|---|---|---|
| Assigned staff | Read task | Staff member's assigned task in an active site membership | Allow |
| Staff from another site | Read task | Task outside active site scope | Deny |
| Site supervisor | Reassign task | Task and eligible recipient in the supervisor's site | Allow if workflow guards pass |
| Site supervisor | Export tasks | Export spans that site and another site | Deny unless a separate cross-site grant applies |
| Notification job | Deliver reminder | Task in job scope and eligibility still valid under the configured execution policy | Allow within scope |

Test with deliberately similar synthetic records across two sites and tenants. Verify direct reads, filtered lists, exports, and job outcomes. After revocation, verify the documented effective time and expected results for a cached session and previously queued work. Verify that audit entries provide decision context without copying task contents.
