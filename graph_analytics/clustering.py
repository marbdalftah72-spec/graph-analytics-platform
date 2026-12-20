"""Clustering coefficients and triangles."""
from __future__ import annotations
from itertools import combinations
from .utils import mean

def local_clustering(g):
    ug=g.to_undirected() if g.directed else g
    out={}
    for n in ug.nodes:
        neigh=[v for v in ug.neighbors(n) if v!=n]
        k=len(neigh)
        if k<2:
            out[n]=0.0; continue
        links=sum(1 for a,b in combinations(neigh,2) if ug.has_edge(a,b))
        out[n]=2*links/(k*(k-1))
    return out

def average_clustering(g):
    vals=local_clustering(g)
    return mean(vals.values()) if vals else 0.0

def triangles(g):
    ug=g.to_undirected() if g.directed else g
    tris=[]
    nodes=sorted(ug.nodes,key=str)
    for a,b,c in combinations(nodes,3):
        if ug.has_edge(a,b) and ug.has_edge(b,c) and ug.has_edge(a,c):
            tris.append((a,b,c))
    return tris

def triangle_count(g):
    return len(triangles(g))

def transitivity(g):
    ug=g.to_undirected() if g.directed else g
    tri=triangle_count(ug)*3
    triples=0
    for n in ug.nodes:
        k=len([v for v in ug.neighbors(n) if v!=n])
        triples+=k*(k-1)//2
    return tri/triples if triples else 0.0

def core_numbers(g):
    ug=g.to_undirected() if g.directed else g.copy()
    core={}; k=0
    remaining=set(ug.nodes)
    # Batagelj-Zaversnik simplified peeling
    deg={n:ug.degree(n) for n in ug.nodes}
    while remaining:
        # pick min degree node
        v=min(remaining,key=lambda x:deg[x])
        k=max(k,deg[v]); core[v]=k; remaining.remove(v)
        for nb in ug.neighbors(v):
            if nb in remaining:
                deg[nb]=max(0,deg[nb]-1)
    return core
