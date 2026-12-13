# AI Incident Response Procedure

**Document ID:** IR-AI-001 | **Status:** Draft — simulated

## Incident examples
PHI exposure through prompts/logs/vendor; unsafe or fabricated clinical output; prompt injection; unauthorized access or model tampering; unexpected behavior after update; failure to escalate; AI service outage.

## Roles
Incident Commander coordinates. Security investigates and contains. Privacy assesses privacy implications. Clinical Safety/CMO delegate handles patient-safety decisions. Legal/Compliance advise on obligations. System Owner coordinates system/vendor actions.

## Response lifecycle
1. **Identify/report:** capture time, system, model/version, workflow, data, observed behavior, immediate safety concern.
2. **Triage:** assess patient safety, PHI, confidentiality, integrity, availability, scope, exploitation, and suspension need.
3. **Contain:** disable AI feature, block integration, revoke credentials, isolate components, switch to manual workflow, preserve logs, contact vendor.
4. **Investigate:** preserve prompts, outputs, versions, access logs, configuration, data lineage, and timeline.
5. **Eradicate/recover:** remediate, validate, restore known-good configuration, obtain approvals before resuming.
6. **Notify/document:** Privacy, Legal, and Compliance determine applicable obligations and timelines. Do not invent deadlines.
7. **Lessons learned:** root-cause analysis, risk/control updates, corrective actions, reassessment.

## Severity guide
SEV-1 Critical: credible immediate patient-safety threat or widespread sensitive-data exposure.
SEV-2 High: material unsafe output, confirmed unauthorized access, significant workflow impact.
SEV-3 Moderate: limited, contained issue without immediate safety threat.
SEV-4 Low: minor anomaly or policy issue.

## Resumption
Root cause understood; remediation validated; relevant stakeholders approve; residual risk and monitoring documented; fallback and rollback remain available.

This playbook does not replace an organization's enterprise incident response plan.
