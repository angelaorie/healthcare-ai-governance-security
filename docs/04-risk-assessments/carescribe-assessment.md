# CareScribe — AI Risk and Impact Assessment
**ID:** AIA-001 | **Provisional tier:** High | **Status:** Simulated desk assessment

## Intended use
Draft clinical documentation from encounter audio/text and approved context. A clinician reviews, corrects and approves every note before official-record finalization. No autonomous diagnosis or treatment decision is in scope.

## Data flow to validate
Encounter source → approved capture/transcription → vendor/model processing → draft note → clinician review/edit → EHR finalization. Logs, support access, retention, subprocessors and training use are unresolved due-diligence questions.

## Impact analysis
- **Safety:** fabricated/omitted facts, incorrect negation, wrong attribution or automation bias could affect care.
- **Privacy:** encounter content may contain PHI; retention, training use and vendor access need evidence.
- **Security:** prompt injection in imported text, compromised accounts, excessive permissions, insecure integration and data exfiltration are credible.
- **Fairness/accessibility:** speech recognition may vary by accent, language, disability or clinical context.
- **Reliability:** output may change across model versions, specialties, noise conditions and note types.
- **Oversight:** approval must be meaningful; users need source context and ability to edit, reject and escalate.

## Required controls before any pilot
Approved PHI environment and Privacy/Security review; BAA/contract review where applicable; training-use/retention/deletion/subprocessor verification; SSO/MFA/least privilege/encryption/logging; AI-draft labeling; clinician approval before finalization; representative validation with limitations; prompt-injection and data-leakage tests; version tracking/change notice/rollback; manual downtime workflow; monitoring for corrections, omissions, incidents and subgroup differences.

## Synthetic evaluation plan
Test negation, ambiguous speech, missing details, conflicting sources, unsupported requests, malicious instructions embedded in imported text and varied speech patterns. Record expected behavior, observed output, severity and reviewer. Synthetic testing is not clinical validation.

## Recommendation
**Defer production approval** until clinical, privacy, security, vendor and validation evidence is reviewed. Simulated recommendation only.
