# Healthcare AI Governance & Security Program
**Portfolio simulation | Fictional U.S. healthcare provider | Version 1.0**

A practical, end-to-end AI governance program for fictional Meridian Health Network (MHN). All organizations, systems, vendors, people, risk scores, decisions, findings, exercises and metrics are fictional. No PHI, PII, employer data or confidential vendor material is used.

## Eight deliverables
1. [AI Governance Charter](docs/01-governance-charter/ai-governance-charter.md) — scope, committee, accountability and decision rights.
2. [AI Acceptable Use Policy](docs/02-acceptable-use-policy/ai-acceptable-use-policy.md) — approved/prohibited uses, workforce responsibilities and escalation.
3. [AI System Inventory](docs/03-ai-system-inventory/) — ten sample systems, intake questionnaire and tiering methodology.
4. [AI Risk Assessments](docs/04-risk-assessments/) — CareScribe and RxRenew impact/risk assessments.
5. [Third-Party AI Vendor Assessment](docs/05-vendor-assessment/) — questionnaire, evidence method and decision record.
6. [AI Risk Register](docs/06-risk-register/) — 20 risks, scoring, controls, owners and treatment.
7. [AI Incident Response](docs/07-incident-response/) — procedure and two completed simulated tabletop exercises.
8. [Executive Dashboard](docs/08-executive-dashboard/) — synthetic data, metric definitions, calculated snapshot and executive brief.

## Repository structure
```text
healthcare-ai-governance-security/
├── README.md
├── DISCLAIMER.md
├── PROJECT-ROADMAP.md
├── docs/
│   ├── 01-governance-charter/
│   ├── 02-acceptable-use-policy/
│   ├── 03-ai-system-inventory/
│   ├── 04-risk-assessments/
│   ├── 05-vendor-assessment/
│   ├── 06-risk-register/
│   ├── 07-incident-response/
│   └── 08-executive-dashboard/
├── data/        # machine-readable inventory, registers and findings (CSV)
├── dashboard/   # dashboard code and generated output
└── evidence/    # control catalog, test plan and traceability matrix
```

## Scenario
- **CareScribe:** drafts clinical notes; a clinician reviews and approves every note before it enters the official record.
- **RxRenew:** provides prescription-renewal decision support; a clinician makes the final decision. Autonomous prescription execution is prohibited.

## Framework references
NIST AI RMF and Playbook; NIST Generative AI Profile (AI 600-1); ISO/IEC 42001; NIST SP 800-30; NIST SP 800-61; HIPAA Security Rule and NIST SP 800-66 Rev. 2; OWASP Top 10 for LLM Applications. References are not certification or compliance claims; verify current editions and applicability.

## Evidence labels
**Designed** = documented control/process. **Simulated** = fictional tabletop or scenario. **Tested** = test actually run and recorded. **Production-validated** = verified in an authorized real operating environment. This portfolio does not claim production validation. A written policy does not prove control effectiveness.

## Rebuild dashboard
From repository root: `python dashboard/build_dashboard.py` (Python standard library only).

## Data safety and disclaimer
Never commit PHI, PII, credentials, API keys, production logs, employer data or confidential vendor documents. This is an educational simulation, not legal, medical, regulatory, compliance or security advice, HIPAA attestation, clinical validation, or evidence of production deployment. Real use requires clinical, privacy, legal, security, compliance, procurement and executive review.
