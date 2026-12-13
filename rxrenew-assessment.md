# RxRenew — AI Risk and Impact Assessment

**Assessment ID:** AIA-002 | **Status:** Draft — simulated

## Use case
Evaluates routine prescription-renewal requests and provides a recommendation or escalation flag for clinician review. It does not issue, transmit, or execute prescriptions.

## Principal risks
Stale/incomplete clinical information; missed contraindication or interaction; patient-record mismatch; hallucinated or misinterpreted data; subgroup performance differences; failure to escalate; automation bias; unauthorized model/rule changes; PHI exposure; prompt injection; poor auditability; scope creep toward autonomous execution.

## Safeguards to evaluate
Clinician retains final decision; data-freshness and identity checks; missing/contradictory/out-of-scope data trigger escalation; clinical rule validation by qualified personnel; subgroup evaluation; version/change control; access controls, logging, encryption; explicit prohibition on autonomous execution; monitoring and rollback.

## Synthetic tests
Test stale data, missing fields, identity mismatch, conflicting inputs, unsupported requests, and escalation routing. Do not use results to claim medical efficacy or clinical safety.

## Preliminary recommendation
Decision-support pilot only, subject to review and approval. No autonomous prescription execution.
