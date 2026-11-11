"""Counterexample/sensitivity: no gap disclosure; same worlds and graph omissions."""
from consentfault.experiment import Config,trial,write_csv
from pathlib import Path
rows=[]
for seed in range(30):
    for reveal in (True,False):
        r,_=trial(Config(),seed,0,1,1,0,3,reveal_gaps=reveal)
        for x in r: x['gap_disclosed']=reveal
        rows.extend(r)
Path('results/sensitivity').mkdir(parents=True,exist_ok=True)
write_csv('results/sensitivity/hidden_gap.csv',rows)
