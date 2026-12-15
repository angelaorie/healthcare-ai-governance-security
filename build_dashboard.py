from pathlib import Path
import csv, json
ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent

def rows(path):
    with path.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def tally(items, key):
    out = {}
    for item in items:
        out[item[key]] = out.get(item[key], 0) + 1
    return out

systems = rows(ROOT/'data/ai-system-inventory.csv')
risks = rows(ROOT/'docs/06-risk-register/risk-register.csv')
vendors = rows(ROOT/'data/vendor-findings.csv')
incidents = rows(ROOT/'data/incidents-and-exercises.csv')
actions = rows(ROOT/'data/corrective-actions.csv')
open_hc = [r for r in risks if r['Status'] != 'Closed' and r['Inherent_Rating'] in ('High','Critical')]
metrics = {
 'systems_total': len(systems),
 'systems_by_tier': tally(systems, 'Risk_Tier'),
 'systems_by_approval': tally(systems, 'Approval_Status'),
 'risks_total': len(risks),
 'open_high_critical_risks': len(open_hc),
 'open_vendor_findings': sum(v['Status'] != 'Closed' for v in vendors),
 'vendor_findings_by_severity': tally([v for v in vendors if v['Status'] != 'Closed'], 'Severity'),
 'tabletop_exercises': len(incidents),
 'open_corrective_actions': sum(a['Status'] != 'Closed' for a in actions),
 'data_note': 'Synthetic portfolio data only; not production metrics or control-effectiveness evidence.'
}
(OUT/'dashboard-metrics.json').write_text(json.dumps(metrics, indent=2), encoding='utf-8')
def table(d):
    return ''.join(f'<tr><td>{k}</td><td>{v}</td></tr>' for k,v in d.items())
html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>MHN AI Governance Dashboard</title>
<style>body{{font:16px system-ui;max-width:1050px;margin:32px auto;padding:0 18px;background:#f5f7fa;color:#17202a}}.warn{{background:#fff0c2;padding:14px;border-radius:8px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px;margin:22px 0}}.card{{background:white;border:1px solid #ddd;border-radius:9px;padding:16px}}.num{{font-size:2rem;font-weight:700}}table{{background:white;border-collapse:collapse;width:100%;margin-bottom:22px}}td,th{{padding:9px;border-bottom:1px solid #ddd;text-align:left}}</style></head><body>
<h1>Meridian Health Network</h1><p>AI Governance &amp; Security Executive Dashboard</p>
<div class="warn"><b>SIMULATED DATA:</b> Fictional portfolio metrics. Not production telemetry, compliance status, clinical outcomes or proof of control effectiveness.</div>
<div class="grid">
<div class="card">Registered systems<div class="num">{metrics['systems_total']}</div></div>
<div class="card">Recorded risks<div class="num">{metrics['risks_total']}</div></div>
<div class="card">Open high/critical risks<div class="num">{metrics['open_high_critical_risks']}</div></div>
<div class="card">Open vendor findings<div class="num">{metrics['open_vendor_findings']}</div></div>
<div class="card">Tabletop exercises<div class="num">{metrics['tabletop_exercises']}</div></div>
<div class="card">Open corrective actions<div class="num">{metrics['open_corrective_actions']}</div></div></div>
<h2>Systems by risk tier</h2><table><tr><th>Tier</th><th>Count</th></tr>{table(metrics['systems_by_tier'])}</table>
<h2>Systems by approval status</h2><table><tr><th>Status</th><th>Count</th></tr>{table(metrics['systems_by_approval'])}</table>
<h2>Open vendor findings by severity</h2><table><tr><th>Severity</th><th>Count</th></tr>{table(metrics['vendor_findings_by_severity'])}</table>
<h2>Executive interpretation</h2><p>CareScribe and RxRenew remain unapproved. Vendor review is deferred. Residual risk ratings are estimates because controls are designed but not implemented or tested.</p>
<p>Rebuild with <code>python dashboard/build_dashboard.py</code>.</p></body></html>'''
(OUT/'index.html').write_text(html, encoding='utf-8')
print('Dashboard generated.')
