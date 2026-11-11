"""Paired randomized simulation with run-level bootstrap uncertainty."""
from dataclasses import dataclass, asdict, replace
from pathlib import Path
import csv, json, random, time, statistics, hashlib, platform
import numpy as np
from .core import Authority, Graph, decide, POLICIES, verify
from .metrics import revocation_metrics
from .media import synthetic,transform,digest,distance

@dataclass(frozen=True)
class Config:
    horizon: int = 80
    revoke_at: int = 30
    ttl: int = 8
    seed_start: int = 0
    seeds: int = 30
    outages: tuple = (0,20,45)
    cache_intervals: tuple = (1,10,30)
    severities: tuple = (0.0,0.5,1.0)
    conflicts: tuple = (0.0,0.5)
    depths: tuple = (1,3)
    bootstrap: int = 1000
    def validate(self):
        if not (0 < self.revoke_at < self.horizon and self.ttl>0 and self.seeds>1):
            raise ValueError('invalid time or trial count')
        if any(x<0 for x in self.outages) or any(x<=0 for x in self.cache_intervals): raise ValueError('invalid network config')
        if any(not 0<=x<=1 for x in (*self.severities,*self.conflicts)): raise ValueError('invalid probability')
        if any(d<1 for d in self.depths) or self.bootstrap<1: raise ValueError('invalid depth/bootstrap')

def trial(c,seed,outage,cache,severity,conflict,depth,reveal_gaps=True):
    rng=random.Random(seed)
    g=Graph(); g.add('root'); parent='root'
    visible={'root'}; complete=True
    # Link loss is an explicit synthetic channel, NOT fitted from the image experiment.
    for i in range(depth):
        n=f'd{i}'; g.add(n,[parent]); parent=n
        if rng.random()<.6*severity: complete=False
        else: visible.add(n)
    required=g.ancestors(parent)
    # A hidden gap loses the root reference; non-root nodes carry local grants.
    if not complete: visible.discard('root')
    visible.add(parent)
    a=Authority('owner'); b=Authority('subject')
    for asset in sorted(required): a.update(asset,0,expires=70)
    a.revoke('root',c.revoke_at)
    b.update(parent,0,allowed=not(rng.random()<conflict),domain='identity',expires=70)
    requirements=[(a,n,'asset') for n in sorted(required)]+[(b,parent,'identity')]
    seen=[x for x in requirements if x[1] in visible]
    # Each policy has an independent cache and query budget, same underlying world.
    output=[]; events=[]
    for policy in POLICIES:
        cached=[]; fetched=0; queries=0; ua=lr=ind=allowed_n=denied_n=0
        decisions=[]; policy_events=[]; elapsed=0.; bytes_sent=0
        for t in range(c.horizon):
            online=not(c.revoke_at-3 <= t < c.revoke_at-3+outage)
            refresh=(t==0 or (online and policy!='static' and (policy=='online' or t-fetched>=cache)))
            received=False; validated=False
            if refresh:
                fetched=t; cached=[]
                for auth,n,domain in seen:
                    s=auth.current(n,t,domain)
                    is_target=(auth is a and n=='root' and s.record.version==2 and not s.record.allowed)
                    received=received or is_target
                    if not verify(s,auth.key.public_key()): raise RuntimeError('bad signature')
                    validated=validated or is_target
                    cached.append(s.record); queries+=1; bytes_sent+=len(s.record.payload())+64
            truth=all((s:=auth.current(n,t,domain)).record.allowed and t<s.record.expires for auth,n,domain in requirements)
            start=time.perf_counter_ns()
            d=decide(policy,cached,t,fetched,online,complete if reveal_gaps else True,c.ttl)
            elapsed+=time.perf_counter_ns()-start
            ua+=int(not truth and d=='accept'); lr+=int(truth and d=='deny'); ind+=int(d=='indeterminate')
            allowed_n+=int(truth); denied_n+=int(not truth)
            decisions.append(d)
            counterfactual=[a.history[('root','asset','publish')][0].record if r.authority=='owner' and r.asset=='root' and r.version==2 else r for r in cached]
            cf=decide(policy,counterfactual,t,fetched,online,complete if reveal_gaps else True,c.ttl)
            supported=d=='deny' and any(r.authority=='owner' and r.asset=='root' and r.version==2 and not r.allowed for r in cached)
            event=dict(seed=seed,outage=outage,cache=cache,severity=severity,conflict=conflict,depth=depth,policy=policy,t=t,truth=int(truth),decision=d,online=int(online),complete=int(complete),revocation_received=int(received),revocation_validated=int(validated),revocation_supported_denial=int(supported),revocation_but_for_denial=int(supported and cf!='deny'),counterfactual_decision=cf)
            events.append(event); policy_events.append(event)
        endpoints=revocation_metrics(policy_events,c.revoke_at,c.horizon)
        withheld=sum(e['truth'] and e['decision']!='accept' for e in events[-c.horizon:])
        output.append(dict(seed=seed,outage=outage,cache=cache,severity=severity,conflict=conflict,depth=depth,policy=policy,
            unauthorized_accepts=ua,unauthorized_denominator=denied_n,legitimate_rejections=lr,legitimate_denominator=allowed_n,
            unauthorized_rate=ua/denied_n if denied_n else None,legitimate_rejection_rate=lr/allowed_n if allowed_n else None,
            legitimate_withheld_rate=withheld/allowed_n if allowed_n else None,indeterminate_rate=ind/c.horizon,
            **endpoints,lineage_coverage=len(visible&required)/len(required),
            query_count=queries,linkable_query_events=queries,transferred_bytes=bytes_sent,decision_ns=elapsed/c.horizon))
    return output,events

def write_csv(path,rows):
    with open(path,'w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def run(c,out):
    c.validate(); out=Path(out)
    if out.exists() and any(out.iterdir()): raise FileExistsError('refusing to overwrite results: '+str(out))
    out.mkdir(parents=True,exist_ok=True)
    config=json.dumps(asdict(c),sort_keys=True,indent=2); (out/'config.json').write_text(config)
    rows=[]
    with open(out/'decisions.csv','w',newline='') as f:
        writer=None
        import itertools
        for outage,cache,severity,conflict,depth in itertools.product(c.outages,c.cache_intervals,c.severities,c.conflicts,c.depths):
            for seed in range(c.seed_start,c.seed_start+c.seeds):
                r,events=trial(c,seed,outage,cache,severity,conflict,depth); rows.extend(r)
                if writer is None: writer=csv.DictWriter(f,fieldnames=list(events[0])); writer.writeheader()
                writer.writerows(events)
    write_csv(out/'runs.csv',rows)
    # Aggregate only after each run is reduced; paired differences share world and seed.
    summaries=[]; brng=np.random.default_rng(20261110)
    for policy in POLICIES:
        subset=[r for r in rows if r['policy']==policy]
        for metric in ('unauthorized_rate','legitimate_rejection_rate','legitimate_withheld_rate','indeterminate_rate','lineage_coverage','query_count','decision_ns'):
            # Resample seed clusters: conditions from one seed are not independent.
            clusters=[statistics.mean(r[metric] for r in subset if r['seed']==s and r[metric] is not None) for s in range(c.seed_start,c.seed_start+c.seeds)]
            means=np.mean(brng.choice(clusters,(c.bootstrap,c.seeds),replace=True),axis=1)
            summaries.append(dict(policy=policy,metric=metric,mean=statistics.mean(clusters),low=float(np.quantile(means,.025)),high=float(np.quantile(means,.975)),seed_clusters=c.seeds))
    write_csv(out/'summary.csv',summaries)
    pairs=[]
    for base in ('cached','online','lease'):
        for metric in ('unauthorized_rate','legitimate_withheld_rate','indeterminate_rate'):
            diffs=[]
            for s in range(c.seed_start,c.seed_start+c.seeds):
                a=[r[metric] for r in rows if r['seed']==s and r['policy']=='guarded' and r[metric] is not None]
                b=[r[metric] for r in rows if r['seed']==s and r['policy']==base and r[metric] is not None]
                diffs.append(statistics.mean(a)-statistics.mean(b))
            boot=np.mean(brng.choice(diffs,(c.bootstrap,c.seeds)),axis=1)
            pairs.append(dict(baseline=base,metric=metric,guarded_minus_baseline=statistics.mean(diffs),low=float(np.quantile(boot,.025)),high=float(np.quantile(boot,.975))))
    write_csv(out/'paired.csv',pairs)
    media=[]
    for seed in range(50):
        original=synthetic(seed)
        for sev in c.severities:
            im=original
            for depth in range(1,4):
                im=transform(im,sev)
                media.append(dict(seed=seed,severity=sev,depth=depth,exact_match=int(digest(im)==digest(original)),same_source=1,hash_distance=distance(original,im),candidate_match=int(distance(original,im)<=8)))
                unrelated=synthetic(seed+10000)
                media.append(dict(seed=seed,severity=sev,depth=depth,exact_match=0,same_source=0,hash_distance=distance(unrelated,im),candidate_match=int(distance(unrelated,im)<=8)))
    write_csv(out/'media.csv',media)
    synthetic(1).save(out/'synthetic_original.png'); transform(synthetic(1),1).save(out/'synthetic_transformed.png')
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,axes=plt.subplots(1,2,figsize=(10,4))
    for ax,metric,title in zip(axes,('unauthorized_rate','legitimate_withheld_rate'),('Unauthorized acceptance','Legitimate use withheld')):
        sr=[r for r in summaries if r['metric']==metric]
        ax.bar([r['policy'] for r in sr],[r['mean'] for r in sr],color='#356c82')
        ax.errorbar(range(len(sr)),[r['mean'] for r in sr],yerr=[[max(0.,r['mean']-r['low']) for r in sr],[max(0.,r['high']-r['mean']) for r in sr]],fmt='none',color='black',capsize=3)
        ax.set_ylim(0,1); ax.set_title(title); ax.set_ylabel('Macro mean over configured conditions')
    fig.tight_layout(); fig.savefig(out/'tradeoff.png',dpi=180); plt.close(fig)
    manifest={'python':platform.python_version(),'platform':platform.platform(),'config_sha256':hashlib.sha256(config.encode()).hexdigest(),'run_rows':len(rows),'decision_rows':len(rows)*c.horizon,'note':'Wall timing is nondeterministic; all decision fields deterministic. Synthetic link loss is independent of measured pixel similarity.'}
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2))
    return manifest
