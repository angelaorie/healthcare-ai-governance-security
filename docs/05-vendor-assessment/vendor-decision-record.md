# Fictional Vendor Due-Diligence Decision Record
**Record:** VDR-001 | **System:** CareScribe | **Decision:** Defer pending evidence | **Status:** Simulated

The fictional vendor questionnaire contains material evidence gaps. No real vendor was assessed.

| Gap | Severity | Required evidence | Owner |
|---|---|---|---|
| BAA and contractual PHI safeguards unconfirmed where applicable | High | Legal-approved terms and agreement | Legal/Privacy |
| Data flow, retention, deletion, training use incomplete | High | Data-flow diagram, retention schedule, contract clauses | Privacy |
| Prompt-injection/exfiltration test evidence absent | High | Threat model and test report | Security |
| Model change notice and rollback unverified | High | Change policy, release process, rollback evidence | System Owner |
| Independent assurance scope not reviewed | Moderate | Current report, scope and exception review | TPRM |
| Recovery test evidence missing | Moderate | BCP/DR evidence and test summary | IT Operations |

**Decision:** Do not approve production PHI processing or clinical workflow use based on this evidence set. Reassess when required evidence is supplied and reviewed by authorized stakeholders.
