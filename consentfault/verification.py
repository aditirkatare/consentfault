"""Exploratory verification only. Provenance fault modes do not depend on pixels."""
import argparse,json,hashlib,platform,statistics,random,itertools
from dataclasses import replace
from pathlib import Path
from .core import Authority,verify,decide
from .lineage import world_graph,observe,assess
from .metrics import revocation_metrics
from .experiment import write_csv
MATCHED=('cached','lease','signal_guard','structural_guard','registered_guard','withhold_all')

def decision(policy,records,t,fetched,online,evidence,view,ttl):
    if policy not in ('static','online',*MATCHED): raise ValueError('unknown policy')
    if policy in ('static','online'): return decide(policy,records,t,fetched,online,True,ttl)
    base=decide('cached' if policy=='cached' else 'lease',records,t,fetched,online,True,ttl)
    if base!='accept': return base
    if policy=='signal_guard' and not view.claimed_complete: return 'indeterminate'
    if policy in ('structural_guard','registered_guard') and (evidence.dangling or evidence.cyclic): return 'indeterminate'
    if policy=='registered_guard' and evidence.registered_coverage is not True: return 'indeterminate'
    if policy=='withhold_all': return 'indeterminate'
    return base

def validated(s,authority,asset,now,domain='asset',purpose='publish'):
    r=s.record
    return (r.authority==authority.name and r.asset==asset and r.domain==domain and r.purpose==purpose and r.issued<=now and verify(s,authority.key.public_key()))

def trial(seed,topology,mode,outage,cache,conflict,horizon=24,revoke_at=8,ttl=4,expiry=20):
    rng=random.Random(seed);g=world_graph(topology);required=g.ancestors('leaf')
    view=observe(g,mode,registered=True);evidence=assess(view,'leaf')
    a=Authority('owner');b=Authority('subject')
    for n in sorted(required): a.update(n,0,expires=expiry)
    revoked=a.revoke('root',revoke_at)
    b.update('leaf',0,allowed=not conflict,domain='identity',expires=expiry)
    needs=[(a,n,'asset') for n in sorted(required)]+[(b,'leaf','identity')]
    seen=sorted(evidence.reachable&required)
    all_events=[];rows=[];outage_start=revoke_at-1+rng.choice((-1,0,1))
    for policy in ('static','online',*MATCHED):
        records=[];fetched=0;queries=0;events=[];payload_bytes=0
        for t in range(horizon):
            online=not(outage_start<=t<outage_start+outage)
            refresh=t==0 or (online and policy!='static' and (policy=='online' or t-fetched>=cache))
            received=False;checked=False
            if refresh:
                records=[];fetched=t
                for auth,n,domain in [(a,n,'asset') for n in seen]+[(b,'leaf','identity')]:
                    s=auth.current(n,t,domain);is_rev=s.record==revoked.record;received=received or is_rev
                    if not validated(s,auth,n,t,domain): raise ValueError('invalid authority response')
                    checked=checked or is_rev
                    records.append(s.record);queries+=1;payload_bytes+=len(s.record.payload())+len(s.signature)
            d=decision(policy,records,t,fetched,online,evidence,view,ttl)
            cf_records=[a.history[('root','asset','publish')][0].record if r==revoked.record else r for r in records]
            cf=decision(policy,cf_records,t,fetched,online,evidence,view,ttl)
            supported=d=='deny' and revoked.record in records
            truth=all((r:=auth.current(n,t,domain).record).allowed and t<r.expires for auth,n,domain in needs)
            events.append(dict(seed=seed,topology=topology,mode=mode,outage=outage,cache=cache,conflict=int(conflict),policy=policy,t=t,online=int(online),truth=int(truth),decision=d,revocation_received=int(received),revocation_validated=int(checked),revocation_supported_denial=int(supported),revocation_but_for_denial=int(supported and cf!='deny'),counterfactual_decision=cf,claimed_complete=int(view.claimed_complete),dangling_count=len(evidence.dangling),registered_coverage=int(evidence.registered_coverage),actual_lineage_coverage=len(evidence.reachable&required)/len(required)))
        allowed=sum(e['truth'] for e in events);denied=horizon-allowed
        ua=sum(not e['truth'] and e['decision']=='accept' for e in events);lw=sum(e['truth'] and e['decision']!='accept' for e in events)
        rows.append(dict(seed=seed,topology=topology,mode=mode,outage=outage,cache=cache,conflict=int(conflict),policy=policy,unauthorized_accepts=ua,unauthorized_denominator=denied,legitimate_withheld=lw,legitimate_denominator=allowed,unauthorized_rate=ua/denied if denied else None,legitimate_withheld_rate=lw/allowed if allowed else None,indeterminate_rate=sum(e['decision']=='indeterminate' for e in events)/horizon,queries=queries,response_bytes=payload_bytes,**revocation_metrics(events,revoke_at,horizon)))
        all_events.extend(events)
    return rows,all_events

def run(config,out):
    if config.get('study_type')!='exploratory_verification': raise ValueError('only exploratory verification authorized')
    if not config.get('seeds') or any(not isinstance(s,int) or s<0 or s>=10000 for s in config['seeds']): raise ValueError('exploratory seeds must be integers below 10000; holdout seeds are reserved')
    out=Path(out)
    if out.exists() and any(out.iterdir()): raise FileExistsError('refusing to overwrite '+str(out))
    out.mkdir(parents=True,exist_ok=True);rows=[];events=[]
    for topology,mode,outage,cache,conflict in itertools.product(config['topologies'],config['modes'],config['outages'],config['cache_intervals'],config['conflicts']):
        if mode=='missing_branch' and topology=='chain': continue
        for seed in config['seeds']:
            r,e=trial(seed,topology,mode,outage,cache,conflict);rows.extend(r);events.extend(e)
    write_csv(out/'runs.csv',rows);write_csv(out/'decisions.csv',events)
    summary=[]
    for topology,mode,policy in itertools.product(config['topologies'],config['modes'],('static','online',*MATCHED)):
        subset=[r for r in rows if (r['topology'],r['mode'],r['policy'])==(topology,mode,policy)]
        if not subset: continue
        s=dict(topology=topology,mode=mode,policy=policy,n=len(subset))
        for m in ('unauthorized_rate','legitimate_withheld_rate'):
            values=[r[m] for r in subset if r[m] is not None];s[m]=statistics.mean(values) if values else None;s[m+'_defined_runs']=len(values)
        for endpoint in ('revocation_receipt','revocation_validation','revocation_caused_denial','stable_nonacceptance'):
            s[endpoint+'_censored']=sum(r[endpoint+'_censored'] for r in subset)
        summary.append(s)
    write_csv(out/'summary.csv',summary)
    (out/'config.json').write_text(json.dumps(config,indent=2)+'\n')
    manifest=dict(study_type=config['study_type'],policy_runs=len(rows),decisions=len(events),python=platform.python_version(),platform=platform.platform(),config_sha256=hashlib.sha256((out/'config.json').read_bytes()).hexdigest(),media_evaluated=False)
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');return manifest

def main():
    p=argparse.ArgumentParser();p.add_argument('--config',required=True);p.add_argument('--out',required=True);args=p.parse_args()
    with open(args.config) as f: config=json.load(f)
    print(json.dumps(run(config,args.out),indent=2))
if __name__=='__main__': main()
