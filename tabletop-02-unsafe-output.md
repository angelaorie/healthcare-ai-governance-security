# Tabletop 02 — Unsafe AI Clinical Output
**ID:** TTX-002 | **Status:** Completed simulated discussion exercise

**Objective:** Exercise response to potentially unsafe generated content in a clinical workflow.

| Inject | Situation | Simulated decision |
|---|---|---|
| 1 | Draft note contains unsupported clinical fact | Stop use of output; correct via approved workflow; report |
| 2 | Similar issue reported by another department | Assess scope/model version; consider broader suspension |
| 3 | Vendor reports recent model update | Preserve version details; compare behavior; pause pending review |
| 4 | Clinical leader asks to resume | Require root-cause analysis, validation, clinical approval and monitoring |

**Findings:** expose model version to owner; provide clinician stop-use/report mechanism; distinguish record correction from incident reporting; define joint resumption criteria.

| Corrective action | Owner | Priority |
|---|---|---|
| Add model version to incident capture form | AI System Owner | High |
| Define clinical stop-use authority | CMO Delegate | High |
| Create regression test pack | Clinical AI Owner | High |
| Test rollback/version pinning | IT + Vendor | High |
| Add output anomaly monitoring | System Owner | Moderate |

**Limitations:** fictional tabletop; no patient was affected and no clinical safety/model performance conclusion is established.
