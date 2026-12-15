# RxRenew — AI Risk and Impact Assessment
**ID:** AIA-002 | **Provisional tier:** High | **Status:** Simulated desk assessment

## Intended use
Prioritizes routine prescription-renewal requests and provides an informational recommendation or escalation flag for qualified clinician review. It does not approve, issue, transmit or execute prescriptions.

## Principal risks
Stale/incomplete clinical context; missed contraindication or interaction; wrong-patient matching; failure to escalate; subgroup performance differences; automation bias; unauthorized model/rule change; PHI exposure; prompt injection; poor auditability; scope creep toward autonomous execution.

## Required safeguards
Identity and record-binding checks; data-freshness rules; missing/conflicting/out-of-scope data routed to a human; clinical governance of criteria; clinician final decision; explicit prohibition on autonomous execution; access controls, audit logs, encryption, model/version control, subgroup evaluation, monitoring, fallback and rollback.

## Synthetic test plan
Test missing fields, stale data, patient identity mismatch, conflicting medication lists, out-of-scope requests and escalation routing. These are not clinical validation and cannot establish medical efficacy or safety.

## Recommendation
**Defer operational approval** pending clinical validation, privacy/security review, vendor due diligence, workflow design and evidence autonomous actions are technically disabled. Scope expansion triggers reassessment.
