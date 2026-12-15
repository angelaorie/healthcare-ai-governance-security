# Executive Dashboard Metric Definitions
Metrics use synthetic CSV source data in `data/`; they are not real operational results.

| Metric | Calculation | Interpretation |
|---|---|---|
| Registered AI systems | Unique system IDs | Inventory count; reconcile against procurement/discovery |
| Systems by tier | Count grouped by risk tier | Portfolio exposure distribution |
| Approval status | Count grouped by status | Governance gate status, not authorization |
| Open high/critical risks | High/critical inherent-rated risks not closed | Prioritization indicator |
| Vendor findings by severity | Open findings grouped by severity | Third-party evidence gaps |
| Incident exercises | Count tabletop records | Preparedness activity, not incident frequency |
| Open corrective actions | Actions not closed | Remediation workload |

Update source CSVs, run `python dashboard/build_dashboard.py`, inspect output and confirm reporting period. Missing evidence is not zero risk. Do not treat designed controls as effective controls.
