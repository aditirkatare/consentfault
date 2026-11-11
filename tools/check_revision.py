"""Independent CSV consistency checks, without calling simulator metric functions."""
import csv,json
from collections import defaultdict
from pathlib import Path
out=Path('results/revision_v2/exploratory')
with (out/'runs.csv').open() as f:runs=list(csv.DictReader(f))
with (out/'decisions.csv').open() as f:events=list(csv.DictReader(f))
fields=['seed','topology','mode','outage','cache','conflict','policy']
def key(r):return tuple(r[k] for k in fields)
groups=defaultdict(list)
for e in events:groups[key(e)].append(e)
checks=0
for r in runs:
 es=groups[key(r)];post=[e for e in es if int(e['t'])>=8]
 assert len(es)==24
 assert sum(int(e['truth']) for e in es)==int(r['legitimate_denominator']);checks+=1
 assert sum(e['truth']=='0' and e['decision']=='accept' for e in es)==int(r['unauthorized_accepts']);checks+=1
 for endpoint,flag in [('revocation_receipt','revocation_received'),('revocation_validation','revocation_validated'),('revocation_caused_denial','revocation_but_for_denial')]:
  times=[int(e['t']) for e in post if e[flag]=='1']
  assert (not times)==bool(int(r[endpoint+'_censored']))
  assert r[endpoint+'_latency']==(str(min(times)-8) if times else '')
  checks+=1
 for e in es:
  if e['revocation_but_for_denial']=='1':
   assert e['decision']=='deny' and e['counterfactual_decision']!='deny' and e['revocation_supported_denial']=='1'
  checks+=1
matched=defaultdict(set)
for r in runs:
 if r['policy'] not in ('static','online'):matched[key(r)[:-1]].add((r['queries'],r['response_bytes']))
assert all(len(v)==1 for v in matched.values())
result={'policy_runs_checked':len(runs),'decision_rows_checked':len(events),'assertion_checks':checks,'matched_worlds_checked':len(matched),'mismatches':0}
Path('results/revision_v2/csv_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
