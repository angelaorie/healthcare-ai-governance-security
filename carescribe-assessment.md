# CareScribe — AI Risk and Impact Assessment

**Assessment ID:** AIA-001 | **Status:** Draft — simulated

## Use case
Generates draft clinical documentation from an encounter. A clinician reviews, corrects, and approves each note before it enters the official record.

## Assumptions to validate
Inputs may include encounter audio/text and approved clinical context. Vendor hosting, retention, training use, and subprocessors remain unknown pending due diligence.

## Principal risks
Hallucinated facts; omissions; incorrect attribution; PHI exposure through prompts/logs; prompt injection; automation bias; subgroup performance variation; model-update behavior changes; inadequate audit trail; service outage.

## Safeguards to evaluate
Clinician approval; clear AI-draft labeling; data minimization; approved PHI environment; contract/BAA review where applicable; encryption; least privilege; logging; prompt-injection testing; output validation; version tracking; fallback workflow; monitoring; reassessment after material changes.

## Synthetic tests
Use fictional narratives with ambiguous speech, missing details, conflicting lists, negation, malicious instructions in imported text, and unsupported requests.

## Preliminary recommendation
Defer production approval until architecture, privacy, vendor, clinical safety, security, and validation evidence is reviewed. Simulated recommendation only.
