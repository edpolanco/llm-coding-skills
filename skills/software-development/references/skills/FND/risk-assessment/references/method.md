# Risk Assessment: decision and record guidance

Library sources: SDLC-001 and SKILL-SPEC-001 v0.1.0; catalog entry SK-FND-004. No external conformity claim.

## Decision sequence
1. Identify assets, actors, affected interfaces, data sensitivity, operational criticality and plausible failure modes.
2. For each risk state cause, event, consequence, likelihood and impact with supporting facts; use UNKNOWN when evidence is absent.
3. Use ordinal likelihood and impact (low, medium, high) without pretending numerical precision. Prioritize high impact regardless of uncertain likelihood.
4. Select T1 only for bounded reversible low-impact work; T2 for standard features or moderate uncertainty; T3 for critical, sensitive, irreversible or major architectural changes. Material uncertainty about high impact requires T3 or a blocker.
5. Assign preventive, detective and recovery controls, accountable owners, verification evidence and residual risk. Separate proposed controls from verified controls.
6. Reassess after mitigation or scope changes; obtain authorized acceptance where required before dependent action.

## Record interpretation
Each item describes one scoped observation or decision. Null means unknown or not collected; explain its significance, never treat it as a pass. Evidence references identify source, version, method and actual result. Redact secret values.

## Field inventory
- `risk_id`: record the applicable risk id for this item; explain missing or inapplicable values.
- `cause`: record the applicable cause for this item; explain missing or inapplicable values.
- `event`: record the applicable event for this item; explain missing or inapplicable values.
- `consequence`: record the applicable consequence for this item; explain missing or inapplicable values.
- `likelihood`: record the applicable likelihood for this item; explain missing or inapplicable values.
- `impact`: record the applicable impact for this item; explain missing or inapplicable values.
- `evidence`: record the applicable evidence for this item; explain missing or inapplicable values.
- `mitigation`: record the applicable mitigation for this item; explain missing or inapplicable values.
- `owner`: record the applicable owner for this item; explain missing or inapplicable values.
- `residual_risk`: record the applicable residual risk for this item; explain missing or inapplicable values.
- `profile`: record the applicable profile for this item; explain missing or inapplicable values.
- `acceptance_ref`: record the applicable acceptance ref for this item; explain missing or inapplicable values.
