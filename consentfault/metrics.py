"""Endpoint-specific event latency and censoring; expiry is not revocation learning."""
def revocation_metrics(events, revoke_at, horizon):
    post=[e for e in events if revoke_at<=e['t']<horizon]
    result={'followup_seconds':horizon-revoke_at}
    for name,flag in [('revocation_receipt','revocation_received'),('revocation_validation','revocation_validated'),('revocation_caused_denial','revocation_but_for_denial'),('first_nonacceptance',None)]:
        first=next((e['t'] for e in post if (e.get(flag,False) if flag else e['decision']!='accept')),None)
        result[name+'_latency']=None if first is None else first-revoke_at
        result[name+'_censored']=int(first is None)
    last=max((e['t'] for e in post if e['decision']=='accept'),default=revoke_at-1)
    result['stable_nonacceptance_latency']=last+1-revoke_at if last+1<horizon else None
    result['stable_nonacceptance_censored']=int(last+1>=horizon)
    result['post_revocation_nonacceptance_count']=sum(e['decision']!='accept' for e in post)
    result['post_revocation_nonacceptance_rate']=result['post_revocation_nonacceptance_count']/len(post) if post else None
    for flag in ['revocation_supported_denial','revocation_but_for_denial']:
        result[flag+'_count']=sum(e.get(flag,False) for e in post)
    return result
