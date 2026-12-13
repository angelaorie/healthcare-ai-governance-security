# Healthcare AI Governance & Security Program
**Portfolio simulation | Fictional U.S. healthcare organization | Work in progress**

This repository demonstrates an enterprise AI governance program for fictional Meridian Health Network (MHN). It includes eight deliverables covering governance, acceptable use, inventory, risk assessment, vendor due diligence, risk treatment, incident response, and executive reporting.

> **Important:** MHN, CareScribe, RxRenew, vendors, decisions, incidents, risk scores, and metrics are fictional. No real PHI or employer information is used. This portfolio is not legal advice, a HIPAA compliance attestation, or evidence of clinical safety.

## Scenario
- **CareScribe:** Generative AI that drafts clinical notes. A clinician reviews and approves every note before it enters the official record.
- **RxRenew:** AI-assisted prescription-renewal decision support. A clinician makes the final decision. Autonomous prescription execution is explicitly out of scope.

## Eight deliverables
1. `01-governance-charter/` — program scope, committee, accountability, decision rights.
2. `02-acceptable-use-policy/` — approved/prohibited uses, workforce responsibilities, escalation.
3. `03-ai-system-inventory/` — sample inventory, intake, risk tiering.
4. `04-ai-risk-assessment/` — privacy, security, fairness, reliability, clinical safety, threat scenarios.
5. `05-third-party-vendor-assessment/` — data handling, model security, contracts, assurance, oversight.
6. `06-ai-risk-register/` — likelihood, impact, controls, owners, treatment, residual risk.
7. `07-ai-incident-response/` — AI failure, misuse, security and privacy incident response.
8. `08-executive-dashboard/` — KPIs/KRIs, approvals, open risks, vendor findings, incidents.

## Framework references
- [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)
- [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/)
- [NIST Generative AI Profile (AI 600-1)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence-profile)
- [ISO/IEC 42001](https://www.iso.org/standard/42001)
- [NIST SP 800-30 Rev. 1](https://csrc.nist.gov/pubs/sp/800/30/r1/final)
- [NIST SP 800-61 Rev. 2](https://csrc.nist.gov/pubs/sp/800/61/r2/final)
- [HHS HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/index.html)
- [NIST SP 800-66 Rev. 2](https://csrc.nist.gov/pubs/sp/800/66/r2/final)
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)

Framework mappings are working references, not claims of certification or compliance. Verify current source versions and exact mappings before real-world use.

## Data
Use fictional governance records and synthetic scenarios. [Synthea](https://github.com/synthetichealth/synthea) can generate synthetic patient records for demonstrations. Never commit PHI, PII, credentials, API keys, production logs, employer data, or confidential vendor documents.

## Evidence status
- **Proposed:** designed, not implemented.
- **Implemented:** process/configuration exists and evidence is recorded.
- **Tested:** a test was performed and documented.
- **Effective:** test evidence supports the intended outcome within the test scope.
- **Gap:** missing, incomplete, or ineffective.
- **Not assessed:** insufficient information.

Do not call a control effective merely because it is written in a policy. Link claims to evidence IDs and test results.

## Suggested build sequence
Organization context → charter → acceptable use → inventory → impact/risk assessments → vendor assessment → risk register/treatment → incident exercise → dashboard → traceability review.

## Disclaimer
This is an educational simulation, not legal, medical, compliance, or security advice. Real deployment requires organization-specific clinical, privacy, legal, security, procurement, and regulatory review.
