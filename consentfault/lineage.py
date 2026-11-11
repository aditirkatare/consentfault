"""Observed ancestry and untrusted assertions; closure is not true completeness."""
from dataclasses import dataclass
from .core import Graph
@dataclass(frozen=True)
class View:
    parents: dict
    claimed_complete: bool
    registered_required: frozenset | None = None
@dataclass(frozen=True)
class Assessment:
    reachable: frozenset
    dangling: frozenset
    cyclic: bool
    registered_coverage: bool | None

def assess(view,leaf):
    reachable,dangling,active=set(),set(),set(); cyclic=False
    def visit(n):
        nonlocal cyclic
        if n in active: cyclic=True; return
        if n in reachable: return
        if n not in view.parents: dangling.add(n); return
        reachable.add(n); active.add(n)
        for p in view.parents[n]: visit(p)
        active.remove(n)
    visit(leaf)
    covered=None if view.registered_required is None else view.registered_required<=reachable
    return Assessment(frozenset(reachable),frozenset(dangling),cyclic,covered)

def world_graph(topology):
    g=Graph();g.add('root')
    if topology=='chain': g.add('mid',['root']);g.add('leaf',['mid'])
    elif topology=='merge':
        g.add('other');g.add('left',['root']);g.add('right',['other']);g.add('leaf',['left','right'])
    elif topology=='diamond':
        g.add('left',['root']);g.add('right',['root']);g.add('leaf',['left','right'])
    else: raise ValueError(topology)
    return g

def observe(g,mode,registered=False):
    parents=dict(g.parents)
    if mode=='complete': claim=True
    elif mode in ('partial','false_complete'):
        del parents['root'];claim=mode=='false_complete'
    elif mode in ('hidden','false_incomplete'):
        del parents['root'];parents={n:tuple(p for p in ps if p!='root') for n,ps in parents.items()};claim=mode=='hidden'
    elif mode=='missing_branch':
        if 'right' not in parents: raise ValueError('requires composite')
        parents['leaf']=tuple(p for p in parents['leaf'] if p!='right');claim=True
    else: raise ValueError(mode)
    return View(parents,claim,frozenset(g.ancestors('leaf')) if registered else None)
