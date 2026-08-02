#!/usr/bin/env python3
"""Extract normalized dependency rows and set metrics from the two raw reports."""
from pathlib import Path
import csv
import json
import re

HERE=Path(__file__).resolve().parent
inputs={'manifest_visible':HERE/'manifest_visible_raw_report.md',
        'manifest_withheld':HERE/'manifest_withheld_raw_report.md'}
rows=[]
for condition,path in inputs.items():
    active=False;heading=''
    for line in path.read_text().splitlines():
        if line.startswith('#'): heading=line.lstrip('#').strip()
        if line.startswith('| Package |'): active=True;continue
        if not active: continue
        if line.startswith('|---') or re.fullmatch(r'[|:\- ]+',line): continue
        if not line.startswith('|'): active=False;continue
        cells=[c.strip() for c in line.strip('|').split('|')]
        if len(cells)<7: continue
        name=cells[0].strip('`')
        rows.append({'condition':condition,'reported_name':name,
          'normalized_name':name.lower().replace('_','-'),'report_section':heading,
          'import_or_module':cells[1],'category_or_grouping':cells[2],
          'evidence':cells[3],'where_detected':cells[4],
          'confidence':cells[5],'status':cells[6]})
with (HERE/'dependencies_normalized.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
sets={c:{r['normalized_name'] for r in rows if r['condition']==c} for c in inputs}
metrics={'manifest_visible_count':len(sets['manifest_visible']),
 'manifest_withheld_count':len(sets['manifest_withheld']),
 'intersection_count':len(sets['manifest_visible']&sets['manifest_withheld']),
 'union_count':len(sets['manifest_visible']|sets['manifest_withheld']),
 'manifest_visible_only_count':len(sets['manifest_visible']-sets['manifest_withheld']),
 'manifest_withheld_only_count':len(sets['manifest_withheld']-sets['manifest_visible']),
 'manifest_withheld_only':sorted(sets['manifest_withheld']-sets['manifest_visible']),
 'normalization':'lowercase; underscore converted to hyphen'}
(HERE/'set_metrics.json').write_text(json.dumps(metrics,indent=2)+'\n')
print(json.dumps(metrics,indent=2))
