"""Centrality measures."""
from __future__ import annotations
from collections import deque
from .algorithms import bfs_levels, dijkstra

def degree_centrality(g):
    n=len(g)
    if n<=1: return {x:0.0 for x in g.nodes}
    denom=(n-1)*(2 if g.directed else 1)
    return {x:g.degree(x)/denom for x in g.nodes}

def closeness_centrality(g,weighted=False):
    out={}
    n=len(g)
    for s in g.nodes:
        if weighted:
            dist,_=dijkstra(g,s); vals=[d for t,d in dist.items() if t!=s and d!=float('inf')]
        else:
            dist=bfs_levels(g,s); vals=[d for t,d in dist.items() if t!=s]
        if not vals or sum(vals)==0:
            out[s]=0.0
        else:
            # Wasserman-Faust correction for disconnected graphs
            reach=len(vals)
            out[s]=(reach/(n-1))*(reach/sum(vals)) if n>1 else 0.0
    return out

def betweenness_centrality(g,normalized=True):
    # Brandes, unweighted
    nodes=g.nodes; cb={v:0.0 for v in nodes}
    for s in nodes:
        stack=[]; pred={w:[] for w in nodes}; sigma={t:0 for t in nodes}; sigma[s]=1
        dist={t:-1 for t in nodes}; dist[s]=0; q=deque([s])
        while q:
            v=q.popleft(); stack.append(v)
            for w in g.neighbors(v):
                if dist[w]<0:
                    q.append(w); dist[w]=dist[v]+1
                if dist[w]==dist[v]+1:
                    sigma[w]+=sigma[v]; pred[w].append(v)
        delta={v:0.0 for v in nodes}
        while stack:
            w=stack.pop()
            for v in pred[w]:
                if sigma[w]:
                    delta[v]+=(sigma[v]/sigma[w])*(1+delta[w])
            if w!=s: cb[w]+=delta[w]
    if not g.directed:
        for v in cb: cb[v]/=2
    if normalized and len(nodes)>2:
        scale=1/((len(nodes)-1)*(len(nodes)-2))
        if not g.directed: scale*=2
        for v in cb: cb[v]*=scale
    return cb

def pagerank(g,damping=0.85,iterations=100,tol=1e-9):
    n=len(g)
    if n==0: return {}
    rank={x:1/n for x in g.nodes}
    for _ in range(iterations):
        new={x:(1-damping)/n for x in g.nodes}
        dangling=sum(rank[x] for x in g.nodes if g.out_degree(x)==0)
        for x in g.nodes: new[x]+=damping*dangling/n
        for u in g.nodes:
            out=g.out_degree(u)
            if out:
                share=damping*rank[u]/out
                for v in g.neighbors(u): new[v]+=share
        if sum(abs(new[x]-rank[x]) for x in rank)<tol:
            rank=new; break
        rank=new
    return rank

def eigenvector_centrality(g,iterations=100,tol=1e-9):
    n=len(g)
    if n==0: return {}
    x={v:1.0 for v in g.nodes}
    for _ in range(iterations):
        # A+I shift avoids bipartite oscillation in power iteration
        new={v:x[v]+sum(x[u] for u in g.predecessors(v)) for v in g.nodes}
        norm=sum(v*v for v in new.values())**0.5
        if norm==0: return {v:0.0 for v in g.nodes}
        new={k:v/norm for k,v in new.items()}
        if sum(abs(new[k]-x[k]) for k in x)<tol:
            x=new; break
        x=new
    return x

def katz_centrality(g,alpha=0.1,beta=1.0,iterations=100):
    x={v:beta for v in g.nodes}
    for _ in range(iterations):
        x={v:beta+alpha*sum(x[u] for u in g.predecessors(v)) for v in g.nodes}
    return x
