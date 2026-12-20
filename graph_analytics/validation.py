"""Graph validation."""
from __future__ import annotations
import math
from dataclasses import dataclass

@dataclass
class Issue:
    level: str  # error|warning|info
    code: str
    message: str
    def to_dict(self): return {"level":self.level,"code":self.code,"message":self.message}

def validate_graph(g,allow_self_loops=False,allow_negative=False,require_connected=False):
    issues=[]
    if len(g)==0:
        issues.append(Issue("error","empty","graph has no nodes"))
    for n in g.isolated_nodes():
        issues.append(Issue("warning","isolated",f"node {n!r} is isolated"))
    if not allow_self_loops:
        for n in g.self_loops():
            issues.append(Issue("warning","self_loop",f"self-loop at {n!r}"))
    for e in g.edges:
        if not math.isfinite(e.weight):
            issues.append(Issue("error","non_finite_weight",f"edge {e.source!r}->{e.target!r} weight not finite"))
        if e.weight<0 and not allow_negative:
            issues.append(Issue("error","negative_weight",f"edge {e.source!r}->{e.target!r} has negative weight"))
        if e.weight==0:
            issues.append(Issue("info","zero_weight",f"edge {e.source!r}->{e.target!r} has zero weight"))
    if require_connected and len(g)>1:
        from .algorithms import connected_components
        comps=connected_components(g)
        if len(comps)>1:
            issues.append(Issue("error","disconnected",f"graph has {len(comps)} components"))
    return issues

def is_valid(g,**kw):
    return not any(i.level=="error" for i in validate_graph(g,**kw))

def validate_edge_list(edges):
    issues=[]
    seen=set()
    for i,e in enumerate(edges):
        if len(e) not in (2,3):
            issues.append(Issue("error","bad_edge",f"edge {i} has length {len(e)}"))
            continue
        key=(e[0],e[1])
        if key in seen:
            issues.append(Issue("warning","duplicate",f"duplicate edge {key!r}"))
        seen.add(key)
        if len(e)==3:
            try: float(e[2])
            except (TypeError,ValueError):
                issues.append(Issue("error","bad_weight",f"edge {i} weight not numeric"))
    return issues
