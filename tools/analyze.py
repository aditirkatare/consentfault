"""Stratified descriptive statistics; no new hypothesis tests."""
import csv,json,statistics,itertools
from pathlib import Path
from consentfault.experiment import write_csv
root=Path('results/main'); rows=list(csv.DictReader(open(root/'runs.csv')))
summary=[]
for outage,cache,sev,conflict,depth,policy in itertools.product(['0','20','45'],['1','10','30'],['0','0.5','1'],['0','0.5'],['1','3'],['static','cached','online','lease','guarded']):
    r=[x for x in rows if (x['outage'],x['cache'],x['severity'],x['conflict'],x['depth'],x['policy'])==(outage,cache,sev,conflict,depth,policy)]
    if not r: continue
    summary.append(dict(outage=outage,cache=cache,severity=sev,conflict=conflict,depth=depth,policy=policy,n=len(r),**{m:statistics.mean(float(x[m]) for x in r if x[m]!='') for m in ['unauthorized_rate','legitimate_withheld_rate','indeterminate_rate','lineage_coverage','query_count']},latency_censored=sum(int(x['latency_censored']) for x in r),uncensored_latency_mean=statistics.mean(float(x['enforcement_latency']) for x in r if x['enforcement_latency']!='') if any(x['enforcement_latency']!='' for x in r) else None))
write_csv(root/'cells.csv',summary)
media=list(csv.DictReader(open(root/'media.csv'))); m=[]
for sev,depth in itertools.product(['0','0.5','1'],['1','2','3']):
    x=[r for r in media if r['severity']==sev and r['depth']==depth]
    if not x: continue
    pos=[r for r in x if r['same_source']=='1'];neg=[r for r in x if r['same_source']=='0']
    m.append(dict(severity=sev,depth=depth,n_positive=len(pos),n_negative=len(neg),exact_recall=statistics.mean(int(r['exact_match']) for r in pos),hash_recall=statistics.mean(int(r['candidate_match']) for r in pos),hash_false_positive_rate=statistics.mean(int(r['candidate_match']) for r in neg)))
write_csv(root/'media_summary.csv',m)
hidden=list(csv.DictReader(open('results/sensitivity/hidden_gap.csv')))
h=[]
for disclose,policy in itertools.product(['True','False'],['online','lease','guarded']):
    r=[x for x in hidden if x['gap_disclosed']==disclose and x['policy']==policy]
    h.append(dict(gap_disclosed=disclose,policy=policy,unauthorized_rate=statistics.mean(float(x['unauthorized_rate']) for x in r),withheld=statistics.mean(float(x['legitimate_withheld_rate']) for x in r)))
write_csv('results/sensitivity/summary.csv',h)
print(json.dumps({'media':m,'hidden':h},indent=2))
