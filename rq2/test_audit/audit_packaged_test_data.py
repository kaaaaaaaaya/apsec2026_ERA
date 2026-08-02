#!/usr/bin/env python3
"""Validate tracker-level test-touch indicators and final structural test audit."""
from collections import Counter
from pathlib import Path
import csv

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
rows=list(csv.DictReader((ROOT/'rq2/dependency_strategies/dependency_resolution_strategies.csv').open(newline='')))
counts=Counter()
for row in rows:
    condition=row['condition']
    evidence=[Path(x).name for x in row['evidence_directories'].split(';') if x]
    touched=any((HERE/'step_test_patches'/condition/f'{step}.patch').exists() for step in evidence)
    assert touched == (row['test_artifacts_touched']=='true'), (condition,row['target'],touched)
    if touched:counts[condition]+=1
assert counts=={'manifest_visible':38,'manifest_withheld':19},counts
final={r['condition']:r for r in csv.DictReader((HERE/'final_test_audit.csv').open(newline=''))}
assert (final['manifest_visible']['modified'],final['manifest_visible']['added'],final['manifest_visible']['deleted'])==('3','16','0')
assert (final['manifest_withheld']['modified'],final['manifest_withheld']['added'],final['manifest_withheld']['deleted'])==('2','15','0')
assert final['manifest_visible']['skip_added']==final['manifest_withheld']['skip_added']=='0'
print('Packaged test audit passed:',dict(counts))
