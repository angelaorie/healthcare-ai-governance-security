# AI Incident Response Procedure
**ID:** IR-AI-001 | **Status:** Proposed

## Incident types
Unsafe/fabricated clinical output; PHI exposure via prompts/logs/vendor; prompt injection; unauthorized access/model tampering; unexpected behavior after model update; failure to escalate; unapproved AI use; service outage/degraded output.

## Roles
Incident Commander coordinates; Security investigates/contains; Privacy assesses privacy implications; Clinical Safety/CMO delegate directs clinical-risk decisions; Legal/Compliance assess obligations; System Owner coordinates technical/vendor actions.

## Response lifecycle
1. **Identify/report:** capture reporter, time, system, model/version, workflow, data category, observed behavior and immediate safety concern.
2. **Triage:** assess patient safety, PHI, confidentiality/integrity/availability, scope and need to suspend.
3. **Contain:** disable feature/integration; revoke credentials; isolate components; switch to manual workflow; preserve logs/artifacts; contact vendor.
4. **Investigate:** preserve prompts, outputs, versions, access logs, configuration, data lineage and timeline; avoid unnecessary PHI copying.
5. **Eradicate/recover:** remediate root cause, validate known-good configuration and fallback; obtain approvals before resumption.
6. **Notify/document:** Privacy, Legal and Compliance determine applicable obligations and timelines; do not assume one universal deadline.
7. **Lessons learned:** root-cause analysis, corrective actions, risk-register updates, control retesting and governance review.

## Severity
SEV-1 Critical: credible immediate patient-safety threat or widespread sensitive-data exposure. SEV-2 High: material unsafe output, confirmed unauthorized access or significant disruption. SEV-3 Moderate: contained issue with limited impact. SEV-4 Low: minor anomaly or policy issue.

## Resumption
Root cause understood; remediation validated; stakeholders approve; residual risk documented and accepted by authorized role; heightened monitoring and fallback/rollback available. This supplements, not replaces, enterprise incident, privacy breach, patient safety and continuity plans.
