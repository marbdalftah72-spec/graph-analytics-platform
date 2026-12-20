"""Graph metrics."""
from __future__ import annotations
from .algorithms import bfs_levels, connected_components, floyd_warshall
from .utils import mean, median, stddev

def density(g):
    n=len(g)
    if n<2: return 0.0
    possible=n*(n-1) if g.directed else n*(n-1)/2
    return g.edge_count()/possible

def average_degree(g):
    return mean([g.degree(n) for n in g.nodes]) if len(g) else 0.0

def degree_distribution(g):
    dist={}
    for n in g.nodes:
        d=g.degree(n); dist[d]=dist.get(d,0)+1
    return dict(sorted(dist.items()))

def degree_stats(g):
    ds=[g.degree(n) for n in g.nodes]
    if not ds: return {"min":0,"max":0,"mean":0.0,"median":0.0,"stddev":0.0}
    return {"min":min(ds),"max":max(ds),"mean":mean(ds),"median":median(ds),"stddev":stddev(ds)}

def diameter(g,weighted=False):
    if len(g)<2: return 0
    best=0
    if weighted:
        allp=floyd_warshall(g)
        vals=[d for row in allp.values() for d in row.values() if d!=float('inf')]
        return max(vals) if vals else 0
    for s in g.nodes:
        dist=bfs_levels(g,s)
        if dist: best=max(best,max(dist.values()))
    return best

def radius(g):
    if len(g)<2: return 0
    ecc=[]
    for s in g.nodes:
        dist=bfs_levels(g,s)
        if len(dist)==len(g): ecc.append(max(dist.values()))
    return min(ecc) if ecc else diameter(g)

def average_path_length(g):
    vals=[]
    for s in g.nodes:
        dist=bfs_levels(g,s)
        vals.extend(d for t,d in dist.items() if t!=s)
    return mean(vals)

def reciprocity(g):
    if not g.directed or g.edge_count()==0: return 0.0
    recip=sum(1 for e in g.edges if g.has_edge(e.target,e.source))
    return recip/g.edge_count()

def assortativity(g):
    # Pearson correlation of degrees at edge ends (undirected view)
    ug=g.to_undirected() if g.directed else g
    pairs=[(ug.degree(e.source),ug.degree(e.target)) for e in ug.edges if e.source!=e.target]
    if len(pairs)<2: return 0.0
    xs=[p[0] for p in pairs]+[p[1] for p in pairs]
    ys=[p[1] for p in pairs]+[p[0] for p in pairs]
    mx,my=mean(xs),mean(ys)
    num=sum((x-mx)*(y-my) for x,y in zip(xs,ys))
    den=(sum((x-mx)**2 for x in xs)*sum((y-my)**2 for y in ys))**0.5
    return num/den if den else 0.0

def summary(g):
    comps=connected_components(g)
    return {
        "name":g.name,"directed":g.directed,"nodes":len(g),"edges":g.edge_count(),
        "density":density(g),"average_degree":average_degree(g),
        "degree_stats":degree_stats(g),"components":len(comps),
        "largest_component":len(comps[0]) if comps else 0,
        "isolated":len(g.isolated_nodes()),"self_loops":len(g.self_loops()),
        "diameter":diameter(g),"average_path_length":average_path_length(g),
        "reciprocity":reciprocity(g),
    }
